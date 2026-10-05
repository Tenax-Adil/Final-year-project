import 'transaction_model.dart';

enum PersonaMode { student, adult }

class UserPersona {
  final PersonaMode mode;
  final double monthlyBudget;
  final List<String> categories;
  final List<TransactionModel> seedTransactions;

  UserPersona({
    required this.mode,
    required this.monthlyBudget,
    required this.categories,
    required this.seedTransactions,
  });

  static UserPersona get student => UserPersona(
        mode: PersonaMode.student,
        monthlyBudget: 6000.0,
        categories: ['All', 'Food & Dining', 'Education', 'Travel & Fuel', 'Other'],
        seedTransactions: [
          TransactionModel(
            id: 'stu-101',
            type: 'DEBIT',
            amount: 80.00,
            bank: 'HDFC',
            accountDigits: '5678',
            merchant: 'Campus Canteen',
            category: 'Food & Dining',
            availableBalance: 3820.00,
            timestamp: 'Today, 1:15 PM',
            dateIso: '2026-10-02',
            rawText: 'Paid Rs.80.00 to Campus Canteen using UPI ref 429381928371. Avl Bal: Rs.3,820.00 - HDFC Bank',
          ),
          TransactionModel(
            id: 'stu-102',
            type: 'DEBIT',
            amount: 240.00,
            bank: 'SBI',
            accountDigits: '1122',
            merchant: 'College Stationery Depot',
            category: 'Education',
            availableBalance: 3580.00,
            timestamp: 'Yesterday, 4:20 PM',
            dateIso: '2026-10-01',
            rawText: 'Paid Rs.240.00 to College Stationery Depot via UPI. Bal: Rs.3,580.00.',
          ),
          TransactionModel(
            id: 'stu-103',
            type: 'DEBIT',
            amount: 350.00,
            bank: 'HDFC',
            accountDigits: '5678',
            merchant: 'PMPML Bus Pass',
            category: 'Travel & Fuel',
            availableBalance: 3230.00,
            timestamp: '28 Sep, 8:40 AM',
            dateIso: '2026-09-28',
            rawText: 'Your A/c 5678 debited for Rs.350.00 for PMPML Bus Pass on 28-Sep-26. Avl Bal: Rs.3,230.00.',
          ),
          TransactionModel(
            id: 'stu-104',
            type: 'DEBIT',
            amount: 1200.00,
            bank: 'HDFC',
            accountDigits: '5678',
            merchant: 'College Exam Fee',
            category: 'Education',
            availableBalance: 2030.00,
            timestamp: '15 Sep, 11:30 AM',
            dateIso: '2026-09-15',
            rawText: 'Paid Rs 1,200.00 to SPPU Exam Section on 15-Sep-26. Ref: EXAM88192.',
          ),
        ],
      );

  static UserPersona get adult => UserPersona(
        mode: PersonaMode.adult,
        monthlyBudget: 25000.0,
        categories: ['All', 'Utilities', 'Travel & Fuel', 'Groceries', 'Food & Dining'],
        seedTransactions: [
          TransactionModel(
            id: 'adu-101',
            type: 'DEBIT',
            amount: 2450.00,
            bank: 'HDFC',
            accountDigits: '5678',
            merchant: 'MSEB Electricity',
            category: 'Utilities',
            availableBalance: 18200.50,
            timestamp: '12 Sep, 10:15 AM',
            dateIso: '2026-09-12',
            rawText: 'Paid Rs 2,450.00 to MSEB Electricity Bill via NetBanking on 12-Sep-26. Ref: MSEB881923.',
          ),
          TransactionModel(
            id: 'adu-102',
            type: 'DEBIT',
            amount: 2890.00,
            bank: 'SBI',
            accountDigits: '1234',
            merchant: 'HPCL Petrol Pump',
            category: 'Travel & Fuel',
            availableBalance: 15310.50,
            timestamp: 'Yesterday, 6:40 PM',
            dateIso: '2026-10-01',
            rawText: 'Rs 2,890.00 debited from A/c XX1234 on 01/10/26 at HPCL Petrol Pump. Bal: Rs 15,310.50.',
          ),
          TransactionModel(
            id: 'adu-103',
            type: 'DEBIT',
            amount: 1299.00,
            bank: 'ICICI',
            accountDigits: '9012',
            merchant: 'Blinkit Groceries',
            category: 'Groceries',
            availableBalance: 14011.50,
            timestamp: '28 Sep, 9:20 AM',
            dateIso: '2026-09-28',
            rawText: 'Paid Rs.1,299.00 to Blinkit using UPI ID user@icici. Avl Bal Rs.14,011.50.',
          ),
          TransactionModel(
            id: 'adu-104',
            type: 'DEBIT',
            amount: 650.00,
            bank: 'HDFC',
            accountDigits: '5678',
            merchant: 'Swiggy Dining',
            category: 'Food & Dining',
            availableBalance: 13361.50,
            timestamp: 'Today, 1:40 PM',
            dateIso: '2026-10-02',
            rawText: 'Your A/c 5678 debited for Rs.650.00 on 02-Oct-26 towards Swiggy. Avl Bal: Rs.13,361.50.',
          ),
        ],
      );
}
