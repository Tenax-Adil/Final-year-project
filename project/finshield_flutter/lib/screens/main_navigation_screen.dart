import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:intl/intl.dart';
import '../constants/app_colors.dart';
import '../models/threat_model.dart';
import '../providers/app_state_providers.dart';
import '../services/regex_parser_service.dart';
import '../services/risk_scoring_service.dart';
import '../services/telephony_bridge_service.dart';
import 'expenses_screen.dart';
import 'security_shield_screen.dart';

class MainNavigationScreen extends ConsumerStatefulWidget {
  const MainNavigationScreen({super.key});

  @override
  ConsumerState<MainNavigationScreen> createState() => _MainNavigationScreenState();
}

class _MainNavigationScreenState extends ConsumerState<MainNavigationScreen> {
  int _currentIndex = 0;

  final List<Widget> _screens = const [
    ExpensesScreen(),
    SecurityShieldScreen(),
  ];

  @override
  void initState() {
    super.initState();
    _setupTelephonyAndSync();
  }

  Future<void> _setupTelephonyAndSync() async {
    // 1. Initialize native SMS listener bridge
    await TelephonyBridgeService.instance.initialize(_handleIncomingSms);

    // 2. Check and request permissions if needed
    final hasPerms = await TelephonyBridgeService.instance.checkPermissions();
    if (hasPerms) {
      // Automatically scan device SMS inbox on app launch to build real context
      ref.read(smsSyncProvider.notifier).syncInbox();
    } else {
      final granted = await TelephonyBridgeService.instance.requestPermissions();
      if (granted) {
        ref.read(smsSyncProvider.notifier).syncInbox();
      }
    }
  }

  Future<void> _handleIncomingSms(String sender, String body, bool wasAborted) async {
    if (body.trim().isEmpty) return;

    // 1. Run Risk Scoring Engine
    final riskResult = await RiskScoringService.instance.evaluateSms(sender, body);

    if (riskResult.verdict == 'SMISHING_THREAT') {
      final threat = ThreatModel(
        id: 'threat-${DateTime.now().millisecondsSinceEpoch}',
        sender: sender,
        body: body,
        riskScore: riskResult.riskScore,
        verdict: riskResult.verdict,
        threatIndicators: riskResult.indicators,
        componentScores: riskResult.componentScores,
        crossValidationMatched: riskResult.crossValidationMatched,
        crossValidationEvidence: riskResult.crossValidationEvidence,
        crossValidationExplanation: riskResult.crossValidationExplanation,
        timestamp: DateFormat('d MMM, h:mm a').format(DateTime.now()),
        latencyMs: riskResult.latencyMs,
      );

      await ref.read(threatsProvider.notifier).addThreat(threat);

      // Show in-app banner alert
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            backgroundColor: const Color(0xFF7F1D1D),
            behavior: SnackBarBehavior.floating,
            shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
            content: Row(
              children: [
                const Text('🛡️', style: TextStyle(fontSize: 20)),
                const SizedBox(width: 10),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      const Text(
                        'Phishing Blocked!',
                        style: TextStyle(fontWeight: FontWeight.w800, color: Colors.white),
                      ),
                      Text(
                        riskResult.crossValidationMatched
                            ? 'Ledger caught false bill claim!'
                            : (riskResult.indicators.firstOrNull ?? 'Threat isolated on-device.'),
                        style: const TextStyle(fontSize: 11, color: Colors.white70),
                      ),
                    ],
                  ),
                ),
              ],
            ),
          ),
        );
      }
    } else {
      // 2. Parse legitimate financial transaction
      final txn = RegexParserService.instance.parseBankingSms(sender, body);
      if (txn != null) {
        await ref.read(transactionsProvider.notifier).addTransaction(txn);

        if (mounted) {
          ScaffoldMessenger.of(context).showSnackBar(
            SnackBar(
              backgroundColor: const Color(0xFF064E3B),
              behavior: SnackBarBehavior.floating,
              shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
              content: Row(
                children: [
                  const Text('✓', style: TextStyle(fontSize: 20, color: Colors.white)),
                  const SizedBox(width: 10),
                  Expanded(
                    child: Text(
                      'Recorded ₹${txn.amount.toStringAsFixed(2)} for ${txn.merchant}',
                      style: const TextStyle(fontWeight: FontWeight.w700, color: Colors.white),
                    ),
                  ),
                ],
              ),
            ),
          );
        }
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    final threats = ref.watch(threatsProvider);

    return Scaffold(
      body: IndexedStack(
        index: _currentIndex,
        children: _screens,
      ),
      bottomNavigationBar: Container(
        decoration: const BoxDecoration(
          color: AppColors.surface,
          border: Border(top: BorderSide(color: AppColors.border, width: 1)),
        ),
        child: BottomNavigationBar(
          currentIndex: _currentIndex,
          onTap: (index) => setState(() => _currentIndex = index),
          backgroundColor: Colors.transparent,
          elevation: 0,
          selectedItemColor: AppColors.cyanAccent,
          unselectedItemColor: AppColors.textDim,
          selectedFontSize: 11,
          unselectedFontSize: 11,
          type: BottomNavigationBarType.fixed,
          items: [
            const BottomNavigationBarItem(
              icon: Icon(Icons.credit_card_outlined),
              activeIcon: Icon(Icons.credit_card),
              label: 'Expenses',
            ),
            BottomNavigationBarItem(
              icon: Badge(
                isLabelVisible: threats.isNotEmpty,
                backgroundColor: AppColors.threatRed,
                label: Text('${threats.length}'),
                child: const Icon(Icons.shield_outlined),
              ),
              activeIcon: Badge(
                isLabelVisible: threats.isNotEmpty,
                backgroundColor: AppColors.threatRed,
                label: Text('${threats.length}'),
                child: const Icon(Icons.shield),
              ),
              label: 'Shield',
            ),
          ],
        ),
      ),
    );
  }
}
