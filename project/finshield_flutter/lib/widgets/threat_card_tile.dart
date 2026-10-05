import 'package:flutter/material.dart';
import '../constants/app_colors.dart';
import '../models/threat_model.dart';

class ThreatCardTile extends StatelessWidget {
  final ThreatModel threat;
  final VoidCallback onDelete;

  const ThreatCardTile({
    super.key,
    required this.threat,
    required this.onDelete,
  });

  @override
  Widget build(BuildContext context) {
    return Container(
      margin: const EdgeInsets.only(bottom: 12),
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: const Color(0xFF17111B),
        borderRadius: BorderRadius.circular(16),
        border: Border.all(color: AppColors.threatRed.withValues(alpha: 0.35)),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: [
              Text(
                'Sender: ${threat.sender}',
                style: const TextStyle(
                  color: Color(0xFFFCA5A5),
                  fontSize: 12,
                  fontWeight: FontWeight.w700,
                ),
              ),
              Row(
                children: [
                  Container(
                    padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 2),
                    decoration: BoxDecoration(
                      color: AppColors.threatRed.withValues(alpha: 0.2),
                      borderRadius: BorderRadius.circular(8),
                      border: Border.all(color: AppColors.threatRed),
                    ),
                    child: Text(
                      '${(threat.riskScore * 100).toInt()}% Threat',
                      style: const TextStyle(
                        color: AppColors.threatRed,
                        fontSize: 10,
                        fontWeight: FontWeight.w800,
                      ),
                    ),
                  ),
                  const SizedBox(width: 8),
                  GestureDetector(
                    onTap: onDelete,
                    child: const Icon(Icons.close, color: AppColors.textDim, size: 16),
                  ),
                ],
              ),
            ],
          ),
          const SizedBox(height: 8),
          Container(
            padding: const EdgeInsets.all(10),
            decoration: BoxDecoration(
              color: Colors.black26,
              borderRadius: BorderRadius.circular(8),
            ),
            child: Text(
              '"${threat.body}"',
              style: const TextStyle(
                color: AppColors.textWhite,
                fontSize: 12,
                height: 1.35,
              ),
            ),
          ),
          if (threat.crossValidationMatched) ...[
            const SizedBox(height: 8),
            Container(
              padding: const EdgeInsets.all(8),
              decoration: BoxDecoration(
                color: AppColors.warningAmberBg,
                borderRadius: BorderRadius.circular(8),
                border: Border.all(color: AppColors.warningAmber.withValues(alpha: 0.4)),
              ),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    '💡 Ledger Proof: ${threat.crossValidationExplanation ?? "Contradicted by local records"}',
                    style: const TextStyle(
                      color: AppColors.warningAmber,
                      fontSize: 11,
                      fontWeight: FontWeight.w700,
                    ),
                  ),
                  if (threat.crossValidationEvidence != null)
                    Text(
                      'Verified: ${threat.crossValidationEvidence!}',
                      style: TextStyle(
                        color: AppColors.warningAmber.withValues(alpha: 0.85),
                        fontSize: 10.5,
                      ),
                    ),
                ],
              ),
            ),
          ],
          const SizedBox(height: 6),
          const Text(
            'Notification suppressed • Isolated on-device',
            style: TextStyle(
              color: AppColors.textDim,
              fontSize: 10,
            ),
          ),
        ],
      ),
    );
  }
}
