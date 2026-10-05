class ThreatModel {
  final String id;
  final String sender;
  final String body;
  final double riskScore; // 0.0 to 1.0
  final String verdict;   // 'SMISHING_THREAT' or 'SUSPICIOUS'
  final List<String> threatIndicators;
  final Map<String, double> componentScores;
  final bool crossValidationMatched;
  final String? crossValidationEvidence;
  final String? crossValidationExplanation;
  final String timestamp;
  final double latencyMs;

  ThreatModel({
    required this.id,
    required this.sender,
    required this.body,
    required this.riskScore,
    required this.verdict,
    required this.threatIndicators,
    required this.componentScores,
    this.crossValidationMatched = false,
    this.crossValidationEvidence,
    this.crossValidationExplanation,
    required this.timestamp,
    required this.latencyMs,
  });

  Map<String, dynamic> toMap() {
    return {
      'id': id,
      'sender': sender,
      'body': body,
      'risk_score': riskScore,
      'verdict': verdict,
      'threat_indicators': threatIndicators.join(';;'),
      'cv_matched': crossValidationMatched ? 1 : 0,
      'cv_evidence': crossValidationEvidence,
      'cv_explanation': crossValidationExplanation,
      'timestamp': timestamp,
      'latency_ms': latencyMs,
    };
  }

  factory ThreatModel.fromMap(Map<String, dynamic> map) {
    return ThreatModel(
      id: map['id']?.toString() ?? '',
      sender: map['sender'] ?? 'Unknown',
      body: map['body'] ?? '',
      riskScore: (map['risk_score'] as num).toDouble(),
      verdict: map['verdict'] ?? 'SMISHING_THREAT',
      threatIndicators: (map['threat_indicators'] as String? ?? '').split(';;').where((s) => s.isNotEmpty).toList(),
      componentScores: {},
      crossValidationMatched: map['cv_matched'] == 1,
      crossValidationEvidence: map['cv_evidence'],
      crossValidationExplanation: map['cv_explanation'],
      timestamp: map['timestamp'] ?? '',
      latencyMs: (map['latency_ms'] as num?)?.toDouble() ?? 0.0,
    );
  }
}
