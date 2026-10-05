import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../constants/app_colors.dart';
import '../models/user_persona.dart';
import '../providers/app_state_providers.dart';
import '../services/telephony_bridge_service.dart';
import '../widgets/spend_hero_card.dart';
import '../widgets/transaction_list_tile.dart';
import 'add_expense_bottom_sheet.dart';

class ExpensesScreen extends ConsumerStatefulWidget {
  const ExpensesScreen({super.key});

  @override
  ConsumerState<ExpensesScreen> createState() => _ExpensesScreenState();
}

class _ExpensesScreenState extends ConsumerState<ExpensesScreen> with WidgetsBindingObserver {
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
      if (granted) {
        ref.read(smsSyncProvider.notifier).syncInbox();
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    final persona = ref.watch(personaProvider);
    final allTransactions = ref.watch(transactionsProvider);
    final activeFilter = ref.watch(categoryFilterProvider);
    final syncState = ref.watch(smsSyncProvider);

    final filteredTransactions = activeFilter == 'All'
        ? allTransactions
        : allTransactions.where((t) => t.category == activeFilter).toList();

    return Scaffold(
      backgroundColor: AppColors.background,
      appBar: AppBar(
        backgroundColor: Colors.transparent,
        elevation: 0,
        title: Row(
          children: [
            const Text('🛡️', style: TextStyle(fontSize: 20)),
            const SizedBox(width: 8),
            Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                const Text(
                  'FinShield',
                  style: TextStyle(
                    color: AppColors.textWhite,
                    fontSize: 18,
                    fontWeight: FontWeight.w800,
                  ),
                ),
                Container(
                  padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 1),
                  decoration: BoxDecoration(
                    color: AppColors.safeGreenBg,
                    borderRadius: BorderRadius.circular(6),
                    border: Border.all(color: AppColors.safeGreen.withValues(alpha: 0.3)),
                  ),
                  child: const Text(
                    'OFFLINE AI',
                    style: TextStyle(
                      color: AppColors.safeGreen,
                      fontSize: 8.5,
                      fontWeight: FontWeight.w800,
                    ),
                  ),
                ),
              ],
            ),
          ],
        ),
        actions: [
          // Sync SMS Inbox Button
          IconButton(
            tooltip: 'Sync SMS Inbox',
            icon: syncState.isSyncing
                ? const SizedBox(
                    width: 18,
                    height: 18,
                    child: CircularProgressIndicator(strokeWidth: 2, color: AppColors.cyanAccent),
                  )
                : const Icon(Icons.sync, color: AppColors.cyanAccent, size: 22),
            onPressed: syncState.isSyncing
                ? null
                : () {
                    ref.read(smsSyncProvider.notifier).syncInbox();
                  },
          ),
          // Persona Badge Toggle Button
          Padding(
            padding: const EdgeInsets.only(right: 6),
            child: ActionChip(
              backgroundColor: AppColors.border,
              side: const BorderSide(color: AppColors.borderHighlight),
              label: Text(
                persona.mode == PersonaMode.student ? '🎓 Student' : '💼 Adult',
                style: const TextStyle(
                  color: AppColors.textWhite,
                  fontSize: 11.5,
                  fontWeight: FontWeight.w700,
                ),
              ),
              onPressed: () {
                ref.read(personaProvider.notifier).togglePersona();
              },
            ),
          ),
          // Add Manual Cash Expense Button
          IconButton(
            icon: Container(
              width: 30,
              height: 30,
              decoration: const BoxDecoration(
                color: AppColors.primaryBlue,
                shape: BoxShape.circle,
              ),
              child: const Icon(Icons.add, color: Colors.white, size: 18),
            ),
            onPressed: () {
              showModalBottomSheet(
                context: context,
                isScrollControlled: true,
                backgroundColor: Colors.transparent,
                builder: (_) => const AddExpenseBottomSheet(),
              );
            },
          ),
          const SizedBox(width: 4),
        ],
      ),
      body: CustomScrollView(
        slivers: [
          SliverToBoxAdapter(
            child: Padding(
              padding: const EdgeInsets.fromLTRB(16, 6, 16, 16),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  // 1. Permission Warning Banner if not yet granted
                  if (!_hasSmsPermission) ...[
                    Container(
                      margin: const EdgeInsets.only(bottom: 12),
                      padding: const EdgeInsets.all(12),
                      decoration: BoxDecoration(
                        color: const Color(0xFF451A03),
                        borderRadius: BorderRadius.circular(14),
                        border: Border.all(color: Colors.amber.shade700.withValues(alpha: 0.6)),
                      ),
                      child: Row(
                        children: [
                          const Text('⚠️', style: TextStyle(fontSize: 20)),
                          const SizedBox(width: 10),
                          const Expanded(
                            child: Column(
                              crossAxisAlignment: CrossAxisAlignment.start,
                              children: [
                                Text(
                                  'SMS Permission Needed',
                                  style: TextStyle(
                                    color: Colors.amber,
                                    fontSize: 12,
                                    fontWeight: FontWeight.w800,
                                  ),
                                ),
                                SizedBox(height: 2),
                                Text(
                                  'Grant permission to scan your SMS and automatically import your banking expenses.',
                                  style: TextStyle(color: Colors.white70, fontSize: 10.5),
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
                              padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
                              shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(8)),
                            ),
                            child: const Text(
                              'Enable',
                              style: TextStyle(fontWeight: FontWeight.w800, fontSize: 11),
                            ),
                          ),
                        ],
                      ),
                    ),
                  ],

                  // 2. Sync Progress or Status Banner
                  if (syncState.isSyncing) ...[
                    Container(
                      margin: const EdgeInsets.only(bottom: 12),
                      padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
                      decoration: BoxDecoration(
                        color: const Color(0xFF0C2A38),
                        borderRadius: BorderRadius.circular(12),
                        border: Border.all(color: AppColors.cyanAccent.withValues(alpha: 0.4)),
                      ),
                      child: const Row(
                        children: [
                          SizedBox(
                            width: 14,
                            height: 14,
                            child: CircularProgressIndicator(strokeWidth: 2, color: AppColors.cyanAccent),
                          ),
                          SizedBox(width: 10),
                          Expanded(
                            child: Text(
                              'Scanning SMS inbox on phone & updating local ledger...',
                              style: TextStyle(color: AppColors.cyanAccent, fontSize: 11.5, fontWeight: FontWeight.w600),
                            ),
                          ),
                        ],
                      ),
                    ),
                  ] else if (syncState.statusMessage != null) ...[
                    Container(
                      margin: const EdgeInsets.only(bottom: 12),
                      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
                      decoration: BoxDecoration(
                        color: AppColors.cardDark,
                        borderRadius: BorderRadius.circular(12),
                        border: Border.all(color: AppColors.border),
                      ),
                      child: Row(
                        children: [
                          const Text('📥', style: TextStyle(fontSize: 13)),
                          const SizedBox(width: 8),
                          Expanded(
                            child: Text(
                              syncState.statusMessage!,
                              style: const TextStyle(color: AppColors.textDim, fontSize: 11),
                            ),
                          ),
                          GestureDetector(
                            onTap: () => ref.read(smsSyncProvider.notifier).syncInbox(),
                            child: const Icon(Icons.refresh, size: 14, color: AppColors.cyanAccent),
                          ),
                        ],
                      ),
                    ),
                  ],

                  const SpendHeroCard(),
                  const SizedBox(height: 16),

                  // Category Filter Chips
                  SizedBox(
                    height: 34,
                    child: ListView(
                      scrollDirection: Axis.horizontal,
                      children: persona.categories.map((cat) {
                        final isSelected = activeFilter == cat;
                        return Padding(
                          padding: const EdgeInsets.only(right: 6),
                          child: FilterChip(
                            selected: isSelected,
                            backgroundColor: AppColors.cardDark,
                            selectedColor: AppColors.primaryBlue,
                            side: BorderSide(
                              color: isSelected ? AppColors.primaryBlueHover : AppColors.border,
                            ),
                            label: Text(
                              cat,
                              style: TextStyle(
                                color: isSelected ? Colors.white : AppColors.textMuted,
                                fontSize: 11.5,
                                fontWeight: FontWeight.w600,
                              ),
                            ),
                            onSelected: (_) {
                              ref.read(categoryFilterProvider.notifier).state = cat;
                            },
                          ),
                        );
                      }).toList(),
                    ),
                  ),
                  const SizedBox(height: 18),

                  // Section Title
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      const Text(
                        'Recent Transactions',
                        style: TextStyle(
                          color: AppColors.textMuted,
                          fontSize: 12.5,
                          fontWeight: FontWeight.w700,
                        ),
                      ),
                      Row(
                        children: [
                          Text(
                            '${filteredTransactions.length} items',
                            style: const TextStyle(
                              color: AppColors.textDim,
                              fontSize: 12,
                              fontWeight: FontWeight.w600,
                            ),
                          ),
                          const SizedBox(width: 8),
                          TextButton(
                            style: TextButton.styleFrom(
                              padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 2),
                              minimumSize: Size.zero,
                              tapTargetSize: MaterialTapTargetSize.shrinkWrap,
                            ),
                            onPressed: () {
                              ref.read(smsSyncProvider.notifier).syncInbox();
                            },
                            child: const Text(
                              'Scan Inbox',
                              style: TextStyle(color: AppColors.cyanAccent, fontSize: 11, fontWeight: FontWeight.w700),
                            ),
                          ),
                        ],
                      ),
                    ],
                  ),
                ],
              ),
            ),
          ),

          // Transaction List Items
          filteredTransactions.isEmpty
              ? SliverToBoxAdapter(
                  child: Padding(
                    padding: const EdgeInsets.symmetric(vertical: 40),
                    child: Center(
                      child: Column(
                        children: [
                          const Text('📭', style: TextStyle(fontSize: 32)),
                          const SizedBox(height: 8),
                          const Text(
                            'No transactions recorded yet.',
                            style: TextStyle(color: AppColors.textDim, fontSize: 13),
                          ),
                          const SizedBox(height: 12),
                          ElevatedButton.icon(
                            onPressed: () {
                              ref.read(smsSyncProvider.notifier).syncInbox();
                            },
                            icon: const Icon(Icons.sync, size: 16),
                            label: const Text('Scan SMS Inbox Now', style: TextStyle(fontSize: 12)),
                            style: ElevatedButton.styleFrom(
                              backgroundColor: AppColors.primaryBlue,
                              foregroundColor: Colors.white,
                              shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(10)),
                            ),
                          ),
                        ],
                      ),
                    ),
                  ),
                )
              : SliverPadding(
                  padding: const EdgeInsets.symmetric(horizontal: 16),
                  sliver: SliverList(
                    delegate: SliverChildBuilderDelegate(
                      (context, index) {
                        final txn = filteredTransactions[index];
                        return TransactionListTile(
                          transaction: txn,
                          onDelete: () {
                            ref.read(transactionsProvider.notifier).deleteTransaction(txn.id);
                          },
                        );
                      },
                      childCount: filteredTransactions.length,
                    ),
                  ),
                ),
          const SliverToBoxAdapter(child: SizedBox(height: 80)),
        ],
      ),
    );
  }
}
