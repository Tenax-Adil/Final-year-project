class TransactionModel {
  final String id;
  final String type; // 'DEBIT' or 'CREDIT'
  final double amount;
  final String currency;
  final String bank;
  final String accountDigits;
  final String merchant;
  final String category;
  final double? availableBalance;
  final String? referenceId;
  final String timestamp;
  final String dateIso;
  final String rawText;

  TransactionModel({
    required this.id,
    required this.type,
    required this.amount,
    this.currency = 'INR',
    required this.bank,
    required this.accountDigits,
    required this.merchant,
    required this.category,
    this.availableBalance,
    this.referenceId,
    required this.timestamp,
    required this.dateIso,
    required this.rawText,
  });

  Map<String, dynamic> toMap() {
    return {
      'id': id,
      'type': type,
      'amount': amount,
      'currency': currency,
      'bank': bank,
      'account_digits': accountDigits,
      'merchant': merchant,
      'category': category,
      'available_balance': availableBalance,
      'reference_id': referenceId,
      'timestamp': timestamp,
      'date_iso': dateIso,
      'raw_text': rawText,
    };
  }

  factory TransactionModel.fromMap(Map<String, dynamic> map) {
    return TransactionModel(
      id: map['id']?.toString() ?? '',
      type: map['type'] ?? 'DEBIT',
      amount: (map['amount'] as num).toDouble(),
      currency: map['currency'] ?? 'INR',
      bank: map['bank'] ?? 'Unknown',
      accountDigits: map['account_digits'] ?? 'XXXX',
      merchant: map['merchant'] ?? 'Merchant',
      category: map['category'] ?? 'Other',
      availableBalance: map['available_balance'] != null
          ? (map['available_balance'] as num).toDouble()
          : null,
      referenceId: map['reference_id'],
      timestamp: map['timestamp'] ?? '',
      dateIso: map['date_iso'] ?? '',
      rawText: map['raw_text'] ?? '',
    );
  }
}
