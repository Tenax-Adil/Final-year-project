import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:intl/intl.dart';
import '../models/transaction_model.dart';
import '../models/threat_model.dart';
import '../models/user_persona.dart';
import '../services/database_service.dart';
import '../services/regex_parser_service.dart';
import '../services/risk_scoring_service.dart';
import '../services/telephony_bridge_service.dart';

// 1. User Persona Provider (Student vs Adult)
final personaProvider = StateNotifierProvider<PersonaNotifier, UserPersona>((ref) {
  return PersonaNotifier();
});

class PersonaNotifier extends StateNotifier<UserPersona> {
  PersonaNotifier() : super(UserPersona.adult);

  Future<void> togglePersona() async {
    final next = state.mode == PersonaMode.student ? UserPersona.adult : UserPersona.student;
    state = next;
    await DatabaseService.instance.resetToPersona(next);
  }

  Future<void> setPersona(PersonaMode mode) async {
    final next = mode == PersonaMode.student ? UserPersona.student : UserPersona.adult;
    state = next;
    await DatabaseService.instance.resetToPersona(next);
  }
}

// 2. Active Category Filter Chip Provider
final categoryFilterProvider = StateProvider<String>((ref) => 'All');

// 3. Transactions Provider
final transactionsProvider = StateNotifierProvider<TransactionsNotifier, List<TransactionModel>>((ref) {
  return TransactionsNotifier();
});

class TransactionsNotifier extends StateNotifier<List<TransactionModel>> {
  TransactionsNotifier() : super([]) {
    loadTransactions();
  }

  Future<void> loadTransactions() async {
    final list = await DatabaseService.instance.getAllTransactions();
    state = list;
  }

  Future<void> addTransaction(TransactionModel txn) async {
    await DatabaseService.instance.insertTransaction(txn);
    await loadTransactions();
  }

  Future<void> deleteTransaction(String id) async {
    await DatabaseService.instance.deleteTransaction(id);
    await loadTransactions();
  }
}

// 4. Quarantined Threats Provider
final threatsProvider = StateNotifierProvider<ThreatsNotifier, List<ThreatModel>>((ref) {
  return ThreatsNotifier();
});

class ThreatsNotifier extends StateNotifier<List<ThreatModel>> {
  ThreatsNotifier() : super([]) {
    loadThreats();
  }

  Future<void> loadThreats() async {
    final list = await DatabaseService.instance.getAllThreats();
    state = list;
  }

  Future<void> addThreat(ThreatModel threat) async {
    await DatabaseService.instance.insertThreat(threat);
    await loadThreats();
  }

  Future<void> deleteThreat(String id) async {
    await DatabaseService.instance.deleteThreat(id);
    await loadThreats();
  }
}

// 5. Total Spend & Budget Calculations
final totalSpendProvider = Provider<double>((ref) {
  final txns = ref.watch(transactionsProvider);
  return txns
      .where((t) => t.type == 'DEBIT')
      .fold<double>(0.0, (sum, t) => sum + t.amount);
});

final budgetRemainingProvider = Provider<double>((ref) {
  final persona = ref.watch(personaProvider);
  final totalSpend = ref.watch(totalSpendProvider);
  final rem = persona.monthlyBudget - totalSpend;
  return rem < 0 ? 0.0 : rem;
});

final budgetPercentProvider = Provider<double>((ref) {
  final persona = ref.watch(personaProvider);
  final totalSpend = ref.watch(totalSpendProvider);
  final pct = (totalSpend / persona.monthlyBudget) * 100.0;
  return pct > 100.0 ? 100.0 : pct;
});

// 6. SMS Inbox Synchronizer & Scanner Provider
class SmsSyncState {
  final bool isSyncing;
  final int totalScanned;
  final int txnsAdded;
  final int threatsFound;
  final String? lastSyncTime;
  final String? statusMessage;

  const SmsSyncState({
    this.isSyncing = false,
    this.totalScanned = 0,
    this.txnsAdded = 0,
    this.threatsFound = 0,
    this.lastSyncTime,
    this.statusMessage,
  });

  SmsSyncState copyWith({
    bool? isSyncing,
    int? totalScanned,
    int? txnsAdded,
    int? threatsFound,
    String? lastSyncTime,
    String? statusMessage,
  }) {
    return SmsSyncState(
      isSyncing: isSyncing ?? this.isSyncing,
      totalScanned: totalScanned ?? this.totalScanned,
      txnsAdded: txnsAdded ?? this.txnsAdded,
      threatsFound: threatsFound ?? this.threatsFound,
      lastSyncTime: lastSyncTime ?? this.lastSyncTime,
      statusMessage: statusMessage ?? this.statusMessage,
    );
  }
}

final smsSyncProvider = StateNotifierProvider<SmsSyncNotifier, SmsSyncState>((ref) {
  return SmsSyncNotifier(ref);
});

class SmsSyncNotifier extends StateNotifier<SmsSyncState> {
  final Ref ref;
  SmsSyncNotifier(this.ref) : super(const SmsSyncState());

  Future<void> syncInbox({int limit = 300}) async {
    if (state.isSyncing) return;
    state = state.copyWith(isSyncing: true, statusMessage: 'Scanning SMS inbox on device...');

    try {
      final smsList = await TelephonyBridgeService.instance.fetchInboxSms(limit: limit);

      if (smsList.isEmpty) {
        state = state.copyWith(
          isSyncing: false,
          statusMessage: 'No SMS messages found in device inbox.',
        );
        return;
      }

      int newTxns = 0;
      int newThreats = 0;

      for (final sms in smsList) {
        final sender = sms['sender'] as String? ?? 'Unknown';
        final body = sms['body'] as String? ?? '';
        final smsId = sms['id'] as String? ?? '';
        final ts = sms['timestamp'] as int? ?? DateTime.now().millisecondsSinceEpoch;

        if (body.trim().isEmpty) continue;

        // 1. Run Threat Scoring Audit
        final riskResult = await RiskScoringService.instance.evaluateSms(sender, body);
        if (riskResult.verdict == 'SMISHING_THREAT') {
          final threatId = 'threat-${smsId.isNotEmpty ? smsId : body.hashCode}';
          final threat = ThreatModel(
            id: threatId,
            sender: sender,
            body: body,
            riskScore: riskResult.riskScore,
            verdict: riskResult.verdict,
            threatIndicators: riskResult.indicators,
            componentScores: riskResult.componentScores,
            crossValidationMatched: riskResult.crossValidationMatched,
            crossValidationEvidence: riskResult.crossValidationEvidence,
            crossValidationExplanation: riskResult.crossValidationExplanation,
            timestamp: DateFormat('d MMM, h:mm a').format(DateTime.fromMillisecondsSinceEpoch(ts)),
            latencyMs: riskResult.latencyMs,
          );
          await DatabaseService.instance.insertThreat(threat);
          newThreats++;
        }

        // 2. Extract Legitimate Banking Transactions
        final txn = RegexParserService.instance.parseBankingSms(
          sender,
          body,
          timestampMs: ts,
          smsId: smsId,
        );
        if (txn != null) {
          await DatabaseService.instance.insertTransaction(txn);
          newTxns++;
        }
      }

      // Reload state in UI
      await ref.read(transactionsProvider.notifier).loadTransactions();
      await ref.read(threatsProvider.notifier).loadThreats();

      final nowStr = DateFormat('h:mm a').format(DateTime.now());
      state = SmsSyncState(
        isSyncing: false,
        totalScanned: smsList.length,
        txnsAdded: newTxns,
        threatsFound: newThreats,
        lastSyncTime: nowStr,
        statusMessage: 'Scanned ${smsList.length} SMS • $newTxns expenses recorded • $newThreats threats caught',
      );
    } catch (e) {
      state = state.copyWith(isSyncing: false, statusMessage: 'Sync error: $e');
    }
  }
}
