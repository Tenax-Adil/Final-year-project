import 'database_service.dart';
import 'tflite_inference_service.dart';

class RiskEvaluationResult {
  final double riskScore;
  final String verdict; // 'SAFE' or 'SMISHING_THREAT'
  final List<String> indicators;
  final Map<String, double> componentScores;
  final bool crossValidationMatched;
  final String? crossValidationEvidence;
  final String? crossValidationExplanation;
  final double latencyMs;

  RiskEvaluationResult({
    required this.riskScore,
    required this.verdict,
    required this.indicators,
    required this.componentScores,
    this.crossValidationMatched = false,
    this.crossValidationEvidence,
    this.crossValidationExplanation,
    required this.latencyMs,
  });
}

class RiskScoringService {
  static final RiskScoringService instance = RiskScoringService._internal();
  RiskScoringService._internal();

  Future<RiskEvaluationResult> evaluateSms(String sender, String body) async {
    final stopwatch = Stopwatch()..start();
    final lower = body.toLowerCase();
    final indicators = <String>[];

    // Clean and examine sender
    final cleanSender = sender.replaceAll(RegExp(r'[\s\-]'), '');
    final is10Digit = (cleanSender.startsWith('+91') && cleanSender.length == 13) ||
        (cleanSender.length == 10 && RegExp(r'^\d{10}$').hasMatch(cleanSender)) ||
        (cleanSender.startsWith('0') && cleanSender.length == 11 && RegExp(r'^\d{11}$').hasMatch(cleanSender));

    // 1. Context-Aware Cross-Validation ("The Secret Sauce")
    final cvResult = await DatabaseService.instance.auditLedgerForClaim(body);
    bool cvMatched = false;
    String? cvEvidence;
    String? cvExplanation;

    if (cvResult != null && cvResult['matched'] == true) {
      cvMatched = true;
      cvEvidence = cvResult['evidence'];
      cvExplanation = cvResult['explanation'];
      indicators.add("Cross-Check Alert: ${cvResult['explanation']} (${cvResult['evidence']})");
    }

    // 2. R_regex (Keyword heuristics)
    double rRegex = 0.0;
    if (lower.contains('power cut') ||
        lower.contains('electricity') ||
        lower.contains('disconnected') ||
        lower.contains('bijli') ||
        lower.contains('light cut') ||
        lower.contains('bill unpaid') ||
        lower.contains('unpaid bill')) {
      rRegex = 0.70;
      indicators.add("Urgent electricity disconnection scam keyword");
    } else if (lower.contains('kyc') ||
        lower.contains('pan card') ||
        lower.contains('pan') ||
        lower.contains('suspended') ||
        lower.contains('blocked') ||
        lower.contains('account will be') ||
        lower.contains('yono') ||
        lower.contains('apk download')) {
      rRegex = 0.75;
      indicators.add("Account suspension / KYC expiry lure");
    } else if (lower.contains('parcel') ||
        lower.contains('reschedule') ||
        lower.contains('failed delivery') ||
        lower.contains('courier') ||
        lower.contains('package')) {
      rRegex = 0.60;
      indicators.add("Fake delivery rescheduling lure");
    } else if (lower.contains('lottery') ||
        lower.contains('winner') ||
        lower.contains('cashback') ||
        lower.contains('reward') ||
        lower.contains('claim prize')) {
      rRegex = 0.65;
      indicators.add("Unsolicited lottery / reward lure");
    } else if (lower.contains('traffic fine') ||
        lower.contains('challan') ||
        lower.contains('court notice') ||
        lower.contains('arrest warrant')) {
      rRegex = 0.75;
      indicators.add("Fake legal / traffic challan threat");
    }

    // 3. R_URL (Structural URL heuristics)
    double rUrl = 0.0;
    if (lower.contains('bit.ly') ||
        lower.contains('tinyurl.com') ||
        lower.contains('is.gd') ||
        lower.contains('rb.gy') ||
        lower.contains('t.co') ||
        lower.contains('goo.gl')) {
      rUrl = 0.80;
      indicators.add("URL shortener hiding destination domain");
    }
    if (lower.contains('.top') ||
        lower.contains('.xyz') ||
        lower.contains('.cc') ||
        lower.contains('.club') ||
        lower.contains('.link') ||
        lower.contains('.live') ||
        lower.contains('.site') ||
        lower.contains('.vip')) {
      rUrl = 0.95;
      indicators.add("High-risk abusive TLD detected");
    }
    if (RegExp(r'\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b').hasMatch(body)) {
      rUrl = 1.00;
      indicators.add("Raw IP address used instead of legitimate domain");
    }
    if (rUrl == 0.0 &&
        (lower.contains('http://') ||
            lower.contains('https://') ||
            lower.contains('www.') ||
            RegExp(r'\b[a-zA-Z0-9-]+\.(com|org|net|in|co)/[a-zA-Z0-9_-]+').hasMatch(body))) {
      rUrl = 0.60;
      indicators.add("Unsolicited link in message body");
    }

    // 4. R_NLP (On-Device LiteRT Quantized Classifier)
    final rNlp = await TfliteInferenceService.instance.predictThreat(body);
    if (rNlp > 0.70) {
      indicators.add("LiteRT INT8 Neural Network flagged malicious semantics (${(rNlp * 100).toStringAsFixed(1)}%)");
    }

    // 5. P_sender (TRAI format vs 10-digit mobile)
    double pSender = 0.0;
    if (is10Digit && (rRegex > 0 || rUrl > 0 || rNlp > 0.4 || lower.contains('urgent') || lower.contains('pay'))) {
      pSender = 0.45;
      indicators.add("Message received from personal 10-digit mobile SIM ($sender), not an institutional header");
    }

    // Additive Formula
    double riskTotal = (0.35 * rRegex) + (0.40 * rUrl) + (0.25 * rNlp) + pSender;

    // Context Cross-Validation Override
    if (cvMatched) {
      riskTotal = 1.0;
    }

    // If both urgent scam keyword AND personal number OR suspicious link exist
    if ((rRegex >= 0.60 && is10Digit) || (rRegex >= 0.60 && rUrl >= 0.60)) {
      if (riskTotal < 0.75) riskTotal = 0.75;
    }

    // Clamping to [0.0, 1.0]
    if (riskTotal > 1.0) riskTotal = 1.0;
    if (riskTotal < 0.0) riskTotal = 0.0;

    stopwatch.stop();
    final latencyMs = (stopwatch.elapsedMicroseconds / 1000.0);

    final isThreat = riskTotal >= 0.60;

    return RiskEvaluationResult(
      riskScore: riskTotal,
      verdict: isThreat ? 'SMISHING_THREAT' : 'SAFE',
      indicators: indicators,
      componentScores: {
        'R_regex': rRegex,
        'R_URL': rUrl,
        'R_NLP': rNlp,
        'P_sender': pSender,
      },
      crossValidationMatched: cvMatched,
      crossValidationEvidence: cvEvidence,
      crossValidationExplanation: cvExplanation,
      latencyMs: latencyMs,
    );
  }
}
