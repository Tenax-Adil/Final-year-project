import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../constants/app_colors.dart';
import '../providers/app_state_providers.dart';
import '../services/telephony_bridge_service.dart';
import '../widgets/threat_card_tile.dart';

class SecurityShieldScreen extends ConsumerStatefulWidget {
  const SecurityShieldScreen({super.key});

  @override
  ConsumerState<SecurityShieldScreen> createState() => _SecurityShieldScreenState();
}

class _SecurityShieldScreenState extends ConsumerState<SecurityShieldScreen> with WidgetsBindingObserver {
  bool _hasSmsPermission = true;

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addObserver(this);
    _checkPermission();
  }

  @override
  void dispose() {
    WidgetsBinding.instance.removeObserver(this);
    super.dispose();
  }

  @override
  void didChangeAppLifecycleState(AppLifecycleState state) {
    if (state == AppLifecycleState.resumed) {
      _checkPermission();
      TelephonyBridgeService.instance.drainPendingSms();
    }
  }

  Future<void> _checkPermission() async {
    final granted = await TelephonyBridgeService.instance.checkPermissions();
    if (mounted) {
      setState(() {
        _hasSmsPermission = granted;
      });
    }
  }

  Future<void> _requestPermission() async {
    final granted = await TelephonyBridgeService.instance.requestPermissions();
    if (mounted) {
      setState(() {
        _hasSmsPermission = granted;
      });
    }
  }

  void _showTestScamSheet() {
    final bodyController = TextEditingController(
      text: 'Dear customer, your electricity power will be disconnected tonight. Update immediately at bit.ly/power-pay',
    );
    final senderController = TextEditingController(text: '+919876543210');

    showModalBottomSheet(
      context: context,
      isScrollControlled: true,
      backgroundColor: AppColors.cardDark,
      shape: const RoundedRectangleBorder(
        borderRadius: BorderRadius.vertical(top: Radius.circular(24)),
      ),
      builder: (ctx) {
        return Padding(
          padding: EdgeInsets.only(
            left: 20,
            right: 20,
            top: 20,
            bottom: MediaQuery.of(ctx).viewInsets.bottom + 24,
          ),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  const Text(
                    'Simulate Scam SMS',
                    style: TextStyle(
                      color: AppColors.textWhite,
                      fontSize: 16,
                      fontWeight: FontWeight.w800,
                    ),
                  ),
                  IconButton(
                    icon: const Icon(Icons.close, color: AppColors.textDim),
                    onPressed: () => Navigator.pop(ctx),
                  ),
                ],
              ),
              const SizedBox(height: 6),
              const Text(
                'Test how the on-device AI and ledger cross-validation intercepts scam texts.',
                style: TextStyle(color: AppColors.textDim, fontSize: 12),
              ),
              const SizedBox(height: 16),

              // Quick Presets
              Wrap(
                spacing: 8,
                runSpacing: 8,
                children: [
                  ActionChip(
                    backgroundColor: const Color(0xFF1F2937),
                    label: const Text('⚡ Electricity Scam', style: TextStyle(fontSize: 11, color: AppColors.cyanAccent)),
                    onPressed: () {
                      senderController.text = '+919876543210';
                      bodyController.text =
                          'Dear customer, your electricity power will be disconnected tonight. Update immediately at bit.ly/power-pay';
                    },
                  ),
                  ActionChip(
                    backgroundColor: const Color(0xFF1F2937),
                    label: const Text('🏦 SBI / PAN Scam', style: TextStyle(fontSize: 11, color: Color(0xFFFCA5A5))),
                    onPressed: () {
                      senderController.text = '+919988776655';
                      bodyController.text =
                          'Your YONO SBI account is blocked. Update PAN card here to reactivate: bit.ly/sbi-pan';
                    },
                  ),
                  ActionChip(
                    backgroundColor: const Color(0xFF1F2937),
                    label: const Text('📦 Delivery Scam', style: TextStyle(fontSize: 11, color: Color(0xFFFDE68A))),
                    onPressed: () {
                      senderController.text = '+919123456789';
                      bodyController.text =
                          'Failed delivery for your courier package. Reschedule immediately at track-order.xyz';
                    },
                  ),
                ],
              ),
              const SizedBox(height: 14),

              TextField(
                controller: senderController,
                style: const TextStyle(color: AppColors.textWhite, fontSize: 13),
                decoration: InputDecoration(
                  labelText: 'Sender (e.g. +91 9876543210)',
                  labelStyle: const TextStyle(color: AppColors.textDim),
                  filled: true,
                  fillColor: AppColors.surface,
                  border: OutlineInputBorder(borderRadius: BorderRadius.circular(12)),
                ),
              ),
              const SizedBox(height: 12),

              TextField(
                controller: bodyController,
                maxLines: 3,
                style: const TextStyle(color: AppColors.textWhite, fontSize: 13),
                decoration: InputDecoration(
                  labelText: 'SMS Message Body',
                  labelStyle: const TextStyle(color: AppColors.textDim),
                  filled: true,
                  fillColor: AppColors.surface,
                  border: OutlineInputBorder(borderRadius: BorderRadius.circular(12)),
                ),
              ),
              const SizedBox(height: 18),

              SizedBox(
                width: double.infinity,
                height: 48,
                child: ElevatedButton.icon(
                  onPressed: () {
                    final sender = senderController.text.trim();
                    final body = bodyController.text.trim();
                    Navigator.pop(ctx);
                    TelephonyBridgeService.instance.simulateIncomingSms(sender, body);
                  },
                  icon: const Icon(Icons.shield, size: 18),
                  label: const Text('Run Threat Interception', style: TextStyle(fontWeight: FontWeight.w700)),
                  style: ElevatedButton.styleFrom(
                    backgroundColor: AppColors.threatRed,
                    foregroundColor: Colors.white,
                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
                  ),
                ),
              ),
            ],
          ),
        );
      },
    );
  }

  @override
  Widget build(BuildContext context) {
    final threats = ref.watch(threatsProvider);

    return Scaffold(
      backgroundColor: AppColors.background,
      appBar: AppBar(
        backgroundColor: Colors.transparent,
        elevation: 0,
        title: const Text(
          'Security Vault',
          style: TextStyle(
            color: AppColors.textWhite,
            fontSize: 18,
            fontWeight: FontWeight.w800,
          ),
        ),
        actions: [
          TextButton.icon(
            onPressed: _showTestScamSheet,
            icon: const Icon(Icons.bug_report, size: 16, color: AppColors.cyanAccent),
            label: const Text(
              'Test Scam',
              style: TextStyle(color: AppColors.cyanAccent, fontSize: 12, fontWeight: FontWeight.bold),
            ),
          ),
          const SizedBox(width: 8),
        ],
      ),
      body: ListView(
        padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
        children: [
          // SMS Permission Warning if not yet granted
          if (!_hasSmsPermission) ...[
            Container(
              padding: const EdgeInsets.all(14),
              decoration: BoxDecoration(
                color: const Color(0xFF451A03),
                borderRadius: BorderRadius.circular(16),
                border: Border.all(color: Colors.amber.shade700.withValues(alpha: 0.6)),
              ),
              child: Row(
                children: [
                  const Text('⚠️', style: TextStyle(fontSize: 24)),
                  const SizedBox(width: 12),
                  const Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          'SMS Protection Disabled',
                          style: TextStyle(
                            color: Colors.amber,
                            fontSize: 13,
                            fontWeight: FontWeight.w800,
                          ),
                        ),
                        SizedBox(height: 2),
                        Text(
                          'FinShield needs SMS permission to detect scam messages sent to your phone.',
                          style: TextStyle(
                            color: Colors.white70,
                            fontSize: 11,
                          ),
                        ),
                      ],
                    ),
                  ),
                  const SizedBox(width: 8),
                  ElevatedButton(
                    onPressed: _requestPermission,
                    style: ElevatedButton.styleFrom(
                      backgroundColor: Colors.amber.shade600,
                      foregroundColor: Colors.black,
                      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
                      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(10)),
                    ),
                    child: const Text(
                      'Enable',
                      style: TextStyle(fontWeight: FontWeight.w800, fontSize: 12),
                    ),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 16),
          ],

          // Section Title
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: [
              const Text(
                'Quarantined Threats',
                style: TextStyle(
                  color: AppColors.textMuted,
                  fontSize: 12.5,
                  fontWeight: FontWeight.w700,
                ),
              ),
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 2),
                decoration: BoxDecoration(
                  color: AppColors.threatRedBg,
                  borderRadius: BorderRadius.circular(8),
                ),
                child: Text(
                  '${threats.length} Blocked',
                  style: const TextStyle(
                    color: AppColors.threatRed,
                    fontSize: 11,
                    fontWeight: FontWeight.w800,
                  ),
                ),
              ),
            ],
          ),
          const SizedBox(height: 12),

          // Threats List
          if (threats.isEmpty)
            Padding(
              padding: const EdgeInsets.symmetric(vertical: 60),
              child: Center(
                child: Column(
                  children: [
                    const Text('✅', style: TextStyle(fontSize: 32)),
                    const SizedBox(height: 8),
                    const Text(
                      'Zero threats detected.\nYour inbox is secure.',
                      textAlign: TextAlign.center,
                      style: TextStyle(
                        color: AppColors.textDim,
                        fontSize: 13,
                        height: 1.4,
                      ),
                    ),
                    const SizedBox(height: 20),
                    OutlinedButton.icon(
                      onPressed: _showTestScamSheet,
                      icon: const Icon(Icons.bolt, size: 16, color: AppColors.cyanAccent),
                      label: const Text(
                        'Simulate Test Scam SMS',
                        style: TextStyle(color: AppColors.cyanAccent, fontSize: 12),
                      ),
                      style: OutlinedButton.styleFrom(
                        side: const BorderSide(color: AppColors.cyanAccent),
                        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
                      ),
                    ),
                  ],
                ),
              ),
            )
          else
            ...threats.map((t) => ThreatCardTile(
                  threat: t,
                  onDelete: () {
                    ref.read(threatsProvider.notifier).deleteThreat(t.id);
                  },
                )),
          const SizedBox(height: 80),
        ],
      ),
    );
  }
}
