import 'package:intl/intl.dart';
import '../models/transaction_model.dart';

class RegexParserService {
  static final RegexParserService instance = RegexParserService._internal();
  RegexParserService._internal();

  TransactionModel? parseBankingSms(
    String sender,
    String body, {
    int? timestampMs,
    String? smsId,
  }) {
    final lower = body.toLowerCase();

    // 1. Filter out OTPs or promo spam messages
    final isOtp = lower.contains('otp') ||
        lower.contains('verification code') ||
        lower.contains('one time password') ||
        lower.contains('do not share');
    if (isOtp && !lower.contains('debited') && !lower.contains('credited')) {
      return null;
    }

    // 2. Debit vs Credit Classification
    final isDebit = lower.contains('debited') ||
        lower.contains('paid') ||
        lower.contains('spent') ||
        lower.contains('sent') ||
        lower.contains('withdrawn') ||
        lower.contains('purchase') ||
        lower.contains('deducted');

    final isCredit = lower.contains('credited') ||
        lower.contains('received') ||
        lower.contains('deposited') ||
        lower.contains('refund') ||
        lower.contains('cashback');

    if (!isDebit && !isCredit) return null;

    // 3. Amount Extraction
    double amount = 0.0;
    final amtRegexes = [
      RegExp(r'(?:rs\.?|inr|₹)\s*([\d,]+(?:\.\d{1,2})?)', caseSensitive: false),
      RegExp(r'(?:debited|credited|spent|paid|withdrawn)\s+(?:with|by|for)?\s*(?:rs\.?|inr|₹)?\s*([\d,]+(?:\.\d{1,2})?)', caseSensitive: false),
      RegExp(r'\b([\d,]+(?:\.\d{1,2})?)\s*(?:rs\.?|inr|₹)\b', caseSensitive: false),
    ];

    for (final reg in amtRegexes) {
      final match = reg.firstMatch(body);
      if (match != null) {
        final cleanStr = match.group(1)!.replaceAll(',', '');
        final parsed = double.tryParse(cleanStr);
        if (parsed != null && parsed > 0.0) {
          amount = parsed;
          break;
        }
      }
    }

    if (amount <= 0.0) return null;

    // 4. Bank / Financial Institution Detection
    String bank = 'Bank';
    final sUpper = sender.toUpperCase();
    if (sUpper.contains('HDFC') || lower.contains('hdfc')) {
      bank = 'HDFC';
    } else if (sUpper.contains('SBI') || lower.contains('sbi')) {
      bank = 'SBI';
    } else if (sUpper.contains('ICICI') || lower.contains('icici')) {
      bank = 'ICICI';
    } else if (sUpper.contains('AXIS') || lower.contains('axis')) {
      bank = 'AXIS';
    } else if (sUpper.contains('KOTAK') || lower.contains('kotak')) {
      bank = 'KOTAK';
    } else if (sUpper.contains('PNB') || lower.contains('punjab national')) {
      bank = 'PNB';
    } else if (sUpper.contains('BOB') || lower.contains('bank of baroda')) {
      bank = 'Bank of Baroda';
    } else if (sUpper.contains('CANBNK') || lower.contains('canara')) {
      bank = 'Canara Bank';
    } else if (sUpper.contains('PAYTM') || lower.contains('paytm')) {
      bank = 'Paytm Payments';
    } else if (sUpper.contains('UNIONB') || lower.contains('union bank')) {
      bank = 'Union Bank';
    } else if (sUpper.contains('INDUS') || lower.contains('indusind')) {
      bank = 'IndusInd';
    } else if (sUpper.contains('YESB') || lower.contains('yes bank')) {
      bank = 'Yes Bank';
    }

    // 5. Account Digits
    final accRegex = RegExp(r'(?:a\/c|acct|card|xx|\*)\s*(\d{3,4})', caseSensitive: false);
    final accMatch = accRegex.firstMatch(body);
    final accountDigits = accMatch != null ? accMatch.group(1)! : 'XXXX';

    // 6. Merchant / Payee Extraction
    String merchant = isCredit ? 'Credit Transfer' : 'UPI Payment';
    final merchantRegex = RegExp(
      r'(?:to|at|towards|for|info:)\s+([A-Za-z0-9\s&_\.\*]+?)(?:\s+(?:on|using|via|ref|upi|avl|bal|a\/c|\.|\-))',
      caseSensitive: false,
    );
    final mMatch = merchantRegex.firstMatch(body);

    if (mMatch != null && mMatch.group(1)!.trim().isNotEmpty) {
      final rawM = mMatch.group(1)!.trim();
      if (!rawM.toLowerCase().contains('vpa') && !rawM.toLowerCase().contains('ref')) {
        merchant = rawM.length > 25 ? rawM.substring(0, 25).trim() : rawM;
      }
    }

    // Specific well-known brand override for accuracy
    if (lower.contains('swiggy')) {
      merchant = 'Swiggy';
    } else if (lower.contains('zomato')) {
      merchant = 'Zomato';
    } else if (lower.contains('canteen') || lower.contains('mess')) {
      merchant = 'Campus Canteen';
    } else if (lower.contains('mseb') || lower.contains('electricity') || lower.contains('bescom') || lower.contains('power')) {
      merchant = 'MSEB Electricity';
    } else if (lower.contains('hpcl') || lower.contains('petrol') || lower.contains('iocl') || lower.contains('bpcl')) {
      merchant = 'Petrol Pump';
    } else if (lower.contains('blinkit')) {
      merchant = 'Blinkit Groceries';
    } else if (lower.contains('zepto')) {
      merchant = 'Zepto';
    } else if (lower.contains('instamart')) {
      merchant = 'Swiggy Instamart';
    } else if (lower.contains('amazon')) {
      merchant = 'Amazon India';
    } else if (lower.contains('flipkart')) {
      merchant = 'Flipkart';
    } else if (lower.contains('uber')) {
      merchant = 'Uber';
    } else if (lower.contains('ola')) {
      merchant = 'Ola Cabs';
    } else if (lower.contains('salary')) {
      merchant = 'Salary Inflow';
    } else if (lower.contains('recharge') || lower.contains('jio') || lower.contains('airtel')) {
      merchant = 'Telecom / Recharge';
    }

    // 7. Balance Extraction
    double? availableBalance;
    final balRegex = RegExp(r'(?:avl\.?\s*bal\.?|bal\.?|balance)\s*(?:is|:)?\s*(?:rs\.?|inr|₹)?\s*([\d,]+(?:\.\d{1,2})?)', caseSensitive: false);
    final balMatch = balRegex.firstMatch(body);
    if (balMatch != null) {
      availableBalance = double.tryParse(balMatch.group(1)!.replaceAll(',', ''));
    }

    // 8. Categorization
    final category = categorize(merchant, body);

    // 9. Real Timestamp & ISO Date
    final dt = timestampMs != null ? DateTime.fromMillisecondsSinceEpoch(timestampMs) : DateTime.now();
    final timeStr = DateFormat('d MMM, h:mm a').format(dt);
    final dateIso = DateFormat('yyyy-MM-dd').format(dt);

    final txnId = smsId != null && smsId.isNotEmpty
        ? 'sms-$smsId'
        : 'txn-${dt.millisecondsSinceEpoch}-${amount.toInt()}';

    return TransactionModel(
      id: txnId,
      type: isCredit ? 'CREDIT' : 'DEBIT',
      amount: amount,
      bank: bank,
      accountDigits: accountDigits,
      merchant: merchant,
      category: category,
      availableBalance: availableBalance,
      timestamp: timeStr,
      dateIso: dateIso,
      rawText: body,
    );
  }

  String categorize(String merchant, String body) {
    final text = '$merchant $body'.toLowerCase();
    if (text.contains('swiggy') ||
        text.contains('zomato') ||
        text.contains('canteen') ||
        text.contains('mess') ||
        text.contains('cafe') ||
        text.contains('food') ||
        text.contains('dining') ||
        text.contains('restaurant') ||
        text.contains('chai') ||
        text.contains('pizza') ||
        text.contains('burger') ||
        text.contains('bakery')) {
      return 'Food & Dining';
    }
    if (text.contains('petrol') ||
        text.contains('hpcl') ||
        text.contains('iocl') ||
        text.contains('bpcl') ||
        text.contains('fuel') ||
        text.contains('uber') ||
        text.contains('ola') ||
        text.contains('rapido') ||
        text.contains('metro') ||
        text.contains('irctc') ||
        text.contains('train') ||
        text.contains('bus') ||
        text.contains('travel')) {
      return 'Travel & Fuel';
    }
    if (text.contains('electricity') ||
        text.contains('mseb') ||
        text.contains('bescom') ||
        text.contains('power') ||
        text.contains('bijli') ||
        text.contains('bill') ||
        text.contains('water') ||
        text.contains('gas') ||
        text.contains('wifi') ||
        text.contains('broadband') ||
        text.contains('jio') ||
        text.contains('airtel') ||
        text.contains('recharge') ||
        text.contains('dth') ||
        text.contains('tata play') ||
        text.contains('utilities')) {
      return 'Utilities';
    }
    if (text.contains('blinkit') ||
        text.contains('zepto') ||
        text.contains('instamart') ||
        text.contains('mart') ||
        text.contains('grocer') ||
        text.contains('dmart') ||
        text.contains('supermarket') ||
        text.contains('bigbasket') ||
        text.contains('vegetable') ||
        text.contains('fruits')) {
      return 'Groceries';
    }
    if (text.contains('college') ||
        text.contains('stationery') ||
        text.contains('exam') ||
        text.contains('xerox') ||
        text.contains('books') ||
        text.contains('fee') ||
        text.contains('tuition') ||
        text.contains('library') ||
        text.contains('university')) {
      return 'Education';
    }
    if (text.contains('amazon') ||
        text.contains('flipkart') ||
        text.contains('myntra') ||
        text.contains('zara') ||
        text.contains('ajio') ||
        text.contains('clothing') ||
        text.contains('shopping') ||
        text.contains('electronics')) {
      return 'Shopping';
    }
    return 'Other';
  }
}
