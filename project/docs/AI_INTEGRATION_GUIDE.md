# AI & Core Algorithmic Engine Integration Guide
**Project:** Privacy-Preserving On-Device Financial Intelligence & Hybrid Smishing Detection  
**Target Platform:** Flutter (Dart) + Native Android (Kotlin / Java)  
**Model Path:** `ai_engine/models/smishing_classifier_quantized.tflite` (67.62 KB)  
**Vocabulary:** `ai_engine/models/vocab.json`  

---

## 1. Subsystem Architecture Overview
The AI Engine is divided into two decoupled, modular components:
1. **Smishing Defense Engine (`risk_engine/`):** Evaluates incoming SMS in $< 1\text{ ms}$ using our multi-tiered additive risk formula:
   $$\text{Risk}_{\text{Total}} = 0.35 \cdot R_{\text{regex}} + 0.40 \cdot R_{\text{URL}} + 0.25 \cdot R_{\text{NLP}}$$
2. **Deterministic Financial Parser (`regex_engine/`):** Parses legitimate bank messages into structured JSON objects extracting Merchant, Amount, Bank, Account ending digits, and Category in $< 0.5\text{ ms}$.

---

## 2. JSON Data Contracts for Flutter & SQLite

### A. Legitimate Transaction JSON (For Expense Tracking DB)
When `verdict == "SAFE"`, the parser outputs:
```json
{
  "is_financial": true,
  "type": "DEBIT",
  "amount": 450.00,
  "currency": "INR",
  "bank": "HDFC",
  "account_digits": "5678",
  "merchant": "Swiggy",
  "category": "Food & Dining",
  "available_balance": 14250.50,
  "reference_id": "429381928371",
  "parsing_latency_ms": 0.166,
  "raw_text": "Your A/c 5678 is debited for Rs.450.00 on 29-Sep-26 towards Swiggy via UPI ref 429381928371. Avl Bal: Rs.14,250.50 - HDFC Bank"
}
```

**Recommended SQLite Table Schema (`expenses.db`):**
```sql
CREATE TABLE transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    txn_type TEXT NOT NULL,         -- 'DEBIT' or 'CREDIT'
    amount REAL NOT NULL,           -- e.g. 450.00
    currency TEXT DEFAULT 'INR',
    bank TEXT NOT NULL,             -- 'HDFC', 'SBI', 'ICICI'
    account_digits TEXT,            -- '5678'
    merchant TEXT,                  -- 'Swiggy'
    category TEXT NOT NULL,         -- 'Food & Dining', 'Groceries', etc.
    available_balance REAL,
    reference_id TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    raw_text TEXT
);
```

---

### B. Threat Alert JSON (For Security Quarantine & UI Alert)
When `verdict == "SMISHING_THREAT"`, the risk engine outputs:
```json
{
  "final_risk_score": 1.000,
  "verdict": "SMISHING_THREAT",
  "recommended_action": "QUARANTINE_AND_ALERT",
  "component_scores": {
    "R_regex": 0.500,
    "R_URL": 1.000,
    "R_NLP_tflite": 0.9999,
    "Sender_Penalty": 0.450
  },
  "threat_indicators": [
    "Account suspension threat",
    "Abusive high-risk TLD detected: .top",
    "Brand spoofing detected in host: 'sbi' in sbi-yono-update.top",
    "Message received from a personal 10-digit mobile number, not an official bank header"
  ],
  "urls_detected": [
    "http://sbi-yono-update.top/login.php"
  ]
}
```

---

## 3. How to Wire with Flutter

### Option 1: Direct in Flutter via `tflite_flutter`
1. Copy `smishing_classifier_quantized.tflite` and `vocab.json` to your Flutter app's `assets/` folder.
2. In `pubspec.yaml`:
   ```yaml
   dependencies:
     flutter:
       sdk: flutter
     tflite_flutter: ^0.10.4
     sqflite: ^2.3.0
     path_provider: ^2.1.2
     intl: ^0.19.0
   
   flutter:
     assets:
       - assets/smishing_classifier_quantized.tflite
       - assets/vocab.json
   ```
3. Load the model in Dart:
   ```dart
   import 'package:tflite_flutter/tflite_flutter.dart';

   class ThreatDetector {
     late Interpreter _interpreter;

     Future<void> loadModel() async {
       _interpreter = await Interpreter.fromAsset('assets/smishing_classifier_quantized.tflite');
       print('TFLite Model loaded successfully!');
     }

     double predictThreat(List<int> tokenIds) {
       // Input tensor shape: [1, 48]
       var input = [tokenIds];
       // Output tensor shape: [1, 1]
       var output = List.filled(1 * 1, 0.0).reshape([1, 1]);
       _interpreter.run(input, output);
       return output[0][0];
     }
   }
   ```

---

### Option 2: Android Native Background Listener (Kotlin / Java)
To intercept SMS even when the Flutter app is closed:
1. Register `SmsReceiver` in `android/app/src/main/AndroidManifest.xml`:
   ```xml
   <uses-permission android:name="android.permission.RECEIVE_SMS" />
   <uses-permission android:name="android.permission.READ_SMS" />

   <receiver android:name=".SmsReceiver" android:exported="true"
       android:permission="android.permission.BROADCAST_SMS">
       <intent-filter android:priority="999">
           <action android:name="android.provider.Telephony.SMS_RECEIVED" />
       </intent-filter>
   </receiver>
   ```
2. When an SMS arrives in `SmsReceiver.kt`:
   - Extract sender and text.
   - Run the regex check.
   - If threat score $\ge 0.70$, call `abortBroadcast()` to suppress Android's default notification and trigger your custom high-priority Security Alert Dialog!

---

## 4. Live Terminal Demonstration for Review II
Whenever your guide or the external examiner asks to see the running AI engine:
```bash
cd "/home/adil/final year project/project/ai_engine"
./venv/bin/python run_engine_demo.py
```
This runs the full simulated stream of Indian UPI debits, credits, and live phishing attacks with millisecond performance logs.
