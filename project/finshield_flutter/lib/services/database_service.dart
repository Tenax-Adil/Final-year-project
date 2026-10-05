import 'dart:async';
import 'package:sqflite/sqflite.dart';
import 'package:path/path.dart' as p;
import '../models/transaction_model.dart';
import '../models/threat_model.dart';
import '../models/user_persona.dart';

class DatabaseService {
  static final DatabaseService instance = DatabaseService._internal();
  DatabaseService._internal();

  Database? _db;

  Future<Database> get database async {
    if (_db != null) return _db!;
    _db = await _initDatabase();
    return _db!;
  }

  Future<Database> _initDatabase() async {
    final dbPath = await getDatabasesPath();
    final path = p.join(dbPath, 'finshield_ledger.db');

    return await openDatabase(
      path,
      version: 1,
      onCreate: (db, version) async {
        // Transactions table (Local Financial Ledger)
        await db.execute('''
          CREATE TABLE transactions (
            id TEXT PRIMARY KEY,
            type TEXT NOT NULL,
            amount REAL NOT NULL,
            currency TEXT DEFAULT 'INR',
            bank TEXT NOT NULL,
            account_digits TEXT,
            merchant TEXT NOT NULL,
            category TEXT NOT NULL,
            available_balance REAL,
            reference_id TEXT,
            timestamp TEXT NOT NULL,
            date_iso TEXT NOT NULL,
            raw_text TEXT NOT NULL
          )
        ''');

        // Quarantined Threats table (Security Vault)
        await db.execute('''
          CREATE TABLE quarantined_threats (
            id TEXT PRIMARY KEY,
            sender TEXT NOT NULL,
            body TEXT NOT NULL,
            risk_score REAL NOT NULL,
            verdict TEXT NOT NULL,
            threat_indicators TEXT,
            cv_matched INTEGER DEFAULT 0,
            cv_evidence TEXT,
            cv_explanation TEXT,
            timestamp TEXT NOT NULL,
            latency_ms REAL NOT NULL
          )
        ''');

        // Initial default seed (will be augmented by real SMS inbox scan)
        for (var t in UserPersona.adult.seedTransactions) {
          await db.insert('transactions', t.toMap(), conflictAlgorithm: ConflictAlgorithm.replace);
        }
      },
    );
  }

  // ==================== TRANSACTION CRUD ====================
  Future<void> insertTransaction(TransactionModel txn) async {
    final db = await database;
    await db.insert('transactions', txn.toMap(), conflictAlgorithm: ConflictAlgorithm.replace);
  }

  Future<void> insertTransactionsBatch(List<TransactionModel> txns) async {
    final db = await database;
    final batch = db.batch();
    for (final t in txns) {
      batch.insert('transactions', t.toMap(), conflictAlgorithm: ConflictAlgorithm.replace);
    }
    await batch.commit(noResult: true);
  }

  Future<List<TransactionModel>> getAllTransactions() async {
    final db = await database;
    final maps = await db.query('transactions', orderBy: 'date_iso DESC, id DESC');
    return maps.map((m) => TransactionModel.fromMap(m)).toList();
  }

  Future<void> deleteTransaction(String id) async {
    final db = await database;
    await db.delete('transactions', where: 'id = ?', whereArgs: [id]);
  }

  // ==================== THREAT VAULT CRUD ====================
  Future<void> insertThreat(ThreatModel threat) async {
    final db = await database;
    await db.insert('quarantined_threats', threat.toMap(), conflictAlgorithm: ConflictAlgorithm.replace);
  }

  Future<List<ThreatModel>> getAllThreats() async {
    final db = await database;
    final maps = await db.query('quarantined_threats', orderBy: 'timestamp DESC');
    return maps.map((m) => ThreatModel.fromMap(m)).toList();
  }

  Future<void> deleteThreat(String id) async {
    final db = await database;
    await db.delete('quarantined_threats', where: 'id = ?', whereArgs: [id]);
  }

  // ==================== THE "SECRET SAUCE": CONTEXT-AWARE AUDIT ====================
  /// Audits incoming SMS claims against verified past payments in the real local ledger
  Future<Map<String, dynamic>?> auditLedgerForClaim(String messageText) async {
    final lower = messageText.toLowerCase();
    final txns = await getAllTransactions();

    // 1. Electricity / Power cut scam
    if (lower.contains('electricity') ||
        lower.contains('power cut') ||
        lower.contains('power supply') ||
        lower.contains('mseb') ||
        lower.contains('bescom') ||
        lower.contains('bijli') ||
        lower.contains('bill unpaid') ||
        lower.contains('disconnected tonight')) {
      for (var t in txns) {
        final mLower = t.merchant.toLowerCase();
        final rawLower = t.rawText.toLowerCase();
        if (t.category == 'Utilities' ||
            mLower.contains('mseb') ||
            mLower.contains('electricity') ||
            mLower.contains('power') ||
            mLower.contains('bescom') ||
            rawLower.contains('electricity') ||
            rawLower.contains('mseb')) {
          return {
            'matched': true,
            'evidence': 'Paid ₹${t.amount.toStringAsFixed(2)} to ${t.merchant} on ${t.timestamp}',
            'explanation': 'Scammer claims unpaid power bill, but local ledger confirms bill was settled!'
          };
        }
      }
    }

    // 2. Bank Account Suspension / KYC Scam (e.g. "Your SBI/HDFC account is blocked")
    if (lower.contains('blocked') ||
        lower.contains('suspended') ||
        lower.contains('deactivated') ||
        lower.contains('pan expired') ||
        lower.contains('kyc expired')) {
      for (var t in txns) {
        final bLower = t.bank.toLowerCase();
        if ((lower.contains('sbi') && bLower.contains('sbi')) ||
            (lower.contains('hdfc') && bLower.contains('hdfc')) ||
            (lower.contains('icici') && bLower.contains('icici')) ||
            (lower.contains('axis') && bLower.contains('axis')) ||
            (lower.contains('kotak') && bLower.contains('kotak'))) {
          return {
            'matched': true,
            'evidence': 'Recent verified ${t.bank} transaction: ₹${t.amount.toStringAsFixed(2)} on ${t.timestamp}',
            'explanation': 'Scammer claims account is blocked, but local ledger proves active legitimate banking activity!'
          };
        }
      }
    }

    // 3. College / Exam fee scam (for students)
    if (lower.contains('exam fee') ||
        lower.contains('hall ticket') ||
        lower.contains('scholarship blocked') ||
        lower.contains('college dues') ||
        lower.contains('tuition fee')) {
      for (var t in txns) {
        if (t.category == 'Education' ||
            t.merchant.toLowerCase().contains('exam') ||
            t.merchant.toLowerCase().contains('college')) {
          return {
            'matched': true,
            'evidence': 'Paid ₹${t.amount.toStringAsFixed(2)} for ${t.merchant} on ${t.timestamp}',
            'explanation': 'Scammer claims educational dues are pending, but local ledger proves payment was settled!'
          };
        }
      }
    }

    // 4. Mobile / Internet / Recharge Disconnection
    if (lower.contains('recharge expired') ||
        lower.contains('sim blocked') ||
        lower.contains('jio') ||
        lower.contains('airtel') ||
        lower.contains('broadband disconnected')) {
      for (var t in txns) {
        final mLower = t.merchant.toLowerCase();
        if (mLower.contains('jio') ||
            mLower.contains('airtel') ||
            mLower.contains('recharge') ||
            mLower.contains('telecom')) {
          return {
            'matched': true,
            'evidence': 'Paid ₹${t.amount.toStringAsFixed(2)} to ${t.merchant} on ${t.timestamp}',
            'explanation': 'Scammer claims service will be disconnected, but recent recharge was already paid!'
          };
        }
      }
    }

    return null;
  }

  // ==================== RESET PERSONA ====================
  Future<void> resetToPersona(UserPersona persona) async {
    final db = await database;
    await db.delete('transactions');
    await db.delete('quarantined_threats');

    for (var t in persona.seedTransactions) {
      await db.insert('transactions', t.toMap(), conflictAlgorithm: ConflictAlgorithm.replace);
    }
  }
}
