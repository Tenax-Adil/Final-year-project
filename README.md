# FinShield: Privacy-Preserving On-Device Financial Intelligence & Autonomous Smishing Detection System

[![Platform](https://img.shields.io/badge/Platform-Android%20%7C%20Flutter%203-blue.svg)](https://flutter.dev)
[![AI Engine](https://img.shields.io/badge/Edge%20AI-Google%20LiteRT%20INT8-green.svg)](https://ai.google.dev/edge/litert)
[![Privacy](https://img.shields.io/badge/Privacy-100%25%20On--Device%20(Air--Gapped)-success.svg)](#privacy-architecture)
[![Institution](https://img.shields.io/badge/Institution-Zeal%20College%20of%20Engineering%20%26%20Research-navy.svg)](#academic-metadata)
[![Academic Year](https://img.shields.io/badge/Academic%20Year-2026--2027-orange.svg)](#academic-metadata)
[![Review Milestone](https://img.shields.io/badge/Milestone-Project%20Review%20II%20Approved-brightgreen.svg)](#project-milestones)

---

## 📌 Executive Summary

**FinShield** is an air-gapped, privacy-preserving client-side financial intelligence and mobile smishing defense system. Running entirely on-device on Android smartphones, FinShield fuses deterministic banking SMS parsing, dynamic expense tracking, autopay budget analytics, and a multi-stage additive threat scoring engine—**without transmitting a single byte of personal financial data to any cloud server**.

---

## 🎯 The Core Problem & Differentiator

### The Industry Void
* **Personal Finance Apps (e.g., Axio, Walnut, Fold):** Parse SMS transactions accurately but routinely transmit plain-text transactional logs to cloud servers, introducing severe data leakage risks and zero integrated fraud defense.
* **Telecom & Network Filters (e.g., Airtel AI Spam Shield):** Analyze call/SMS metadata at the cell tower and packet level, but operate blind to individual user context.
* **FinShield's "Secret Sauce": Context-Aware Cross-Validation:**  
  Telecom filters cannot know if a user has already paid their electricity bill. When a scammer sends:
  > *"Dear consumer, your electricity power will be disconnected tonight at 9:30 PM. Pay immediately at bit.ly/power-bill"*
  
  FinShield intercepts the incoming SMS at the OS root level, queries the **local SQLite financial ledger**, discovers a verified payment receipt of `₹2,450.00` paid to MSEB Electricity last week, flags the claim as mathematically impossible, suppresses the notification, and quarantines the attack with **100% deterministic confidence**.

---

## 🏗️ System Architecture & Defense Pipeline

```
Incoming SMS (Carrier / SIM)
        │
        ▼
[Android Priority 999 Telephony BroadcastReceiver]
        │
        ├──────────────────────────────────────────────────────┐
        ▼                                                      ▼
[Tier 1: Deterministic Regex Parser]         [Tier 2: Multi-Stage Threat Evaluation]
(< 0.5 ms Latency)                                       │
  • Extracts ₹ Amount, Merchant, Date, Mode               ├─ Context Cross-Validation (Ledger Audit)
  • Updates Local SQLite Ledger                           ├─ R_regex (Scam Keyword Heuristics)
  • Adapts Persona Budget (Student / Adult)               ├─ R_URL (TLD, Bitly, IP Analysis)
                                                          ├─ R_NLP (Google LiteRT INT8 Quantized Model)
                                                          └─ P_sender (TRAI Alphanumeric vs 10-Digit Mobile)
                                                                 │
                                                                 ▼
                                                    Total Risk Score R_total
                                                                 │
                                                 ┌───────────────┴───────────────┐
                                                 ▼                               ▼
                                            Score < 0.60                   Score ≥ 0.60
                                               (SAFE)                  (SMISHING THREAT)
                                                 │                               │
                                        Record in Ledger              • Suppress OS Alert
                                                                      • Quarantine to Shield Vault
                                                                      • Attach Ledger Evidence Proof
```

---

## 🚀 Key Features

* **🛡️ Autonomous Pre-Inbox Interception:** Native Android Telephony BroadcastReceiver (`Priority 999`) intercepts SMS messages before third-party malicious apps or messaging notifications alert the user.
* **🧠 On-Device Google LiteRT INT8 Neural Network:** Edge AI binary classifier trained on over 100,000 synthetic Indian financial texts and real-world benchmark datasets (Mendeley, UCI, SmishX), quantized to **< 130 KB** with **< 5 ms inference latency**.
* **💡 Context-Aware Ledger Cross-Validation:** Automatically verifies incoming disconnection/suspension claims against recent utility and banking debits.
* **👥 Dynamic User Personas:** Seamlessly toggles between:
  * **Student Persona:** Emphasizes micro-expenses, mess subscriptions, library fees, and low-budget thresholds.
  * **Adult Persona:** Focuses on household utilities, rent, credit card statements, and salary inflows.
* **📱 Flutter Dark Glassmorphism UI:** Minimalist, responsive 2-tab navigation (`Expenses` and `Security Vault`) with custom category filters, spending breakdown cards, and in-app scam simulator.
* **🧪 In-App Scam Simulator:** Built-in testing sandbox allowing examiners and users to test pre-canned scams (Electricity bill cut, SBI / PAN card block, Courier delivery reschedule) or custom test texts on-device.

---

## 📂 Repository Directory Structure

```text
.
├── FinShield.apk                              # Production universal Android APK (arm64, armeabi-v7a, x86_64)
├── FinShield_Review_II_revised.pptx           # Latest academic Project Review II presentation deck
├── Project_Review_II_Final_Presentation.pptx   # Final Presentation deck
├── template for project.pptx                  # Institutional presentation template
│
├── MASTER_PROJECT_DOCUMENT.md                 # Complete 20-paper project specification & methodology
├── LITERATURE_REVIEW_ALL_PAPERS.md            # Comprehensive synthesis of 20 peer-reviewed papers
├── COMPLETE_PROJECT_GUIDE.md                  # Complete architectural guide & system specifications
├── MASTER_PPT_PROMPT.md                       # Comprehensive viva defense & slide narrative prompt
├── project_context_specifications.md          # College, department, team & academic metadata
├── Privacy_Preserving_Financial_AI_Master_Guide.pdf # Printable PDF master guide
├── Project_Technical_Report_Printable.pdf     # Academic printable technical report PDF
│
├── build_human_presentation.py                # Active PPT generation script (python-pptx)
├── convert_guide_to_pdf.py                    # PDF rendering engine for master guide
├── generate_printable_academic_pdf.py         # PDF rendering engine for technical report
│
├── diagrams/                                  # 5 official architecture & workflow diagrams (MMD & PNG)
│   ├── diagram_system_architecture.png        # Dual-engine system architecture
│   ├── diagram_methodology_pipeline.png       # 5-stage methodology flow
│   ├── diagram_cross_validation.png           # Contextual cross-validation logic
│   ├── diagram_research_void.png              # Market positioning vs Axio & Airtel
│   └── diagram_project_timeline.png           # Project review & development timeline
│
├── downloaded_datasets/                       # Research benchmark datasets (Mendeley, UCI, SmishX)
├── csv export/                                # IEEE paper search exports & search queries
├── research paper/                            # 20 original peer-reviewed IEEE & Journal PDF papers
│
└── project/
    ├── finshield_flutter/                     # Production Flutter Android mobile app
    │   ├── lib/                               # Dart source code (Clean Architecture, Riverpod)
    │   │   ├── constants/                     # Color palette & design tokens
    │   │   ├── models/                        # Transaction, Threat, and Persona models
    │   │   ├── providers/                     # Riverpod reactive state notifiers
    │   │   ├── screens/                       # Expenses, Security Shield, and Navigation screens
    │   │   ├── services/                      # SQLite, Regex, LiteRT, Risk Engine, Telephony Bridge
    │   │   └── widgets/                       # Spend card, Transaction tile, Threat card
    │   ├── assets/models/                     # smishing_classifier_quantized.tflite & vocab.json
    │   └── android/                           # Native Android Kotlin source (SmsReceiver & MainActivity)
    │
    ├── ai_engine/                             # Python Edge AI training & evaluation pipeline
    │   ├── dataset/                           # 100k synthetic & real-world training datasets
    │   ├── models/                            # Trained INT8 LiteRT model & vocabulary
    │   ├── regex_engine/                      # Deterministic Indian banking regex parser
    │   ├── risk_engine/                       # Additive risk scoring engine
    │   ├── train_and_export_tflite.py         # Quantization and export script
    │   └── run_engine_demo.py                 # Terminal evaluation demo
    │
    ├── web_app/                               # Interactive web demonstration & simulation server
    │   ├── server.py                          # Python HTTP simulation daemon (port 8000)
    │   └── public/                            # Web dashboard UI (HTML5, Vanilla CSS, JS)
    │
    └── docs/                                  # Synchronized documentation & guides
```

---

## 📱 Installation & Testing

### 1. Direct Android Mobile Installation (Physical Device)
1. Download [`FinShield.apk`](./FinShield.apk) directly to your Android smartphone (Android 8.0+ / API 26+).
2. Tap the APK to install (enable "Install unknown apps" if prompted).
3. Open **FinShield** and tap **"Allow"** when prompted for SMS permissions.
4. Test by sending a test SMS from another phone, or use the built-in **"Test Scam"** button in the Security Vault tab.

### 2. Running the Flutter App Locally
```bash
cd project/finshield_flutter
flutter pub get
flutter run
```

### 3. Running the AI Engine Demo
```bash
cd project/ai_engine
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt  # numpy, scikit-learn, ai-edge-litert
python run_engine_demo.py
```

### 4. Running the Web Simulation Dashboard
```bash
cd project/web_app
python3 server.py
# Open http://localhost:8000 in your browser
```

---

## 📚 Literature Review & Theoretical Foundation

FinShield's design is grounded in an exhaustive literature audit of **20 peer-reviewed research papers** across IEEE Access, IEEE Transactions, and top-tier FinTech/Cybersecurity journals:

1. **Domain A: Mobile Smishing, Evasion Resistance & Threat Intelligence (7 Papers)**  
   *Focus:* Zero-day phishing, adversarial character evasion, URL cloaking, and TRAI header spoofing.
2. **Domain B: Privacy-Preserving Offline Expense Architecture & Local Storage (4 Papers)**  
   *Focus:* SQLite encryption, differential privacy, zero cloud transmission, and client-side processing.
3. **Domain C: Intelligent Mobile Budgeting & Predictive Analytics (6 Papers)**  
   *Focus:* User persona modeling, spending anomaly detection, recurring bill forecasting.
4. **Domain D: Document/Invoice OCR & Automated Classification (3 Papers)**  
   *Focus:* Multi-modal receipt parsing and reimbursement classification.

Full analysis available in [`LITERATURE_REVIEW_ALL_PAPERS.md`](./LITERATURE_REVIEW_ALL_PAPERS.md).

---

## 👥 Academic Metadata

* **Institution:** Zeal College of Engineering and Research, Narhe, Pune
* **Department:** Department of Electronics and Computer Engineering (BE ECE)
* **Academic Year:** 2026 – 2027
* **Milestone:** Project Review II Completed & Validated

---

## 📄 License
This project is developed for academic research and capstone review purposes under the Department of Electronics and Computer Engineering, Zeal College of Engineering and Research, Pune.
