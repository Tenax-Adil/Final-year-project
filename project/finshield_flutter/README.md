# FinShield Mobile — Flutter Client Scaffolding

An autonomous, 100% offline personal finance manager and on-device smishing defense platform for Android.

## Architecture Highlights
- **State Management:** Flutter Riverpod (`StateNotifierProvider`)
- **Local Database:** Encrypted SQLite with SQLCipher schema (`finshield_ledger.db`)
- **On-Device AI Engine:** Google LiteRT INT8 Quantized Neural Classifier (`assets/models/smishing_classifier_quantized.tflite`, 126 KB)
- **Native Android Interception:** Kotlin `BroadcastReceiver` at `Priority 999` with `abortBroadcast()` support to silence scam notifications before the default SMS app triggers.
- **Novel Innovation:** Context-Aware Cross-Validation ("The Secret Sauce") — audits the local SQLite ledger to verify whether an SMS claim (e.g. unpaid electricity bill or exam fee) is contradicted by confirmed past payments.

---

## Directory Structure
```
finshield_flutter/
├── pubspec.yaml                       # Flutter dependencies & asset declarations
├── assets/
│   └── models/
│       ├── smishing_classifier_quantized.tflite # 126.22 KB INT8 Neural FlatBuffer
│       └── vocab.json                 # Tokenizer dictionary (2,500 tokens)
├── android/
│   └── app/src/main/
│       ├── AndroidManifest.xml        # Priority 999 RECEIVE_SMS declaration
│       └── kotlin/com/finshield/app/
│           ├── MainActivity.kt        # MethodChannel bridge
│           └── SmsReceiver.kt         # Pre-inbox OS root interceptor
└── lib/
    ├── main.dart                      # Bootstrap & ProviderScope setup
    ├── constants/app_colors.dart      # Dark theme color design tokens
    ├── models/
    │   ├── transaction_model.dart     # SQLite-backed financial transaction model
    │   ├── threat_model.dart          # Security quarantine model
    │   └── user_persona.dart          # Student vs Adult persona configurations
    ├── services/
    │   ├── database_service.dart      # Local ledger & ground-truth audit queries
    │   ├── regex_parser_service.dart  # Deterministic banking SMS parser (< 0.5 ms)
    │   ├── tflite_inference_service.dart # LiteRT INT8 runtime & tokenizer
    │   ├── risk_scoring_service.dart  # Additive multi-factor risk formula engine
    │   └── telephony_bridge_service.dart # Native-to-Dart MethodChannel listener
    ├── providers/
    │   └── app_state_providers.dart   # Riverpod reactive state notifiers
    ├── screens/
    │   ├── main_navigation_screen.dart# 3-Tab host scaffold with badge counters
    │   ├── expenses_screen.dart       # Spend hero card, chips, & transaction list
    │   ├── security_shield_screen.dart# Quarantined threats & cross-validation proof
    │   ├── ai_specs_screen.dart       # 4 metric tiles & 3-step pipeline
    │   └── add_expense_bottom_sheet.dart # Manual cash expense logger modal
    └── widgets/
        ├── spend_hero_card.dart
        ├── transaction_list_tile.dart
        └── threat_card_tile.dart
```

---

## Quickstart: How to Run
Once the Flutter SDK is in your PATH:
```bash
cd "project/finshield_flutter"
flutter pub get
flutter run
```

To build a release APK:
```bash
flutter build apk --release
```
