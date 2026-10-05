# Project Master Context Document: Privacy-Preserving On-Device Financial Intelligence & Hybrid Smishing Detection System

## 1. Project Metadata & Overview

* **Project Title:** Privacy-Preserving On-Device Financial Intelligence and Hybrid Smishing Detection System
* **Institution:** Zeal College of Engineering and Research, Narhe, Pune
* **Department:** Department of Electronics and Computer Engineering (BE ECE)
* **Academic Year:** 2026 – 2027
* **Target Completion Date:** March 2027
* **Immediate Milestone:** Project Review II (October 3, 2026)
* **Team Size:** 3 Members

---

## 2. Problem Statement & Competitive Differentiator

### The Problem
Mobile messaging abuse and financial fraud in India are escalating rapidly due to the ubiquity of UPI payments, mobile banking, and automated SMS notifications. Current market solutions present a severe structural dichotomy:
1. **Personal Finance Managers (e.g., Axio/Walnut):** Track transactions via SMS parsing but lack integrated scam detection and routinely transmit sensitive transaction logs to central cloud servers.
2. **Security Tools (e.g., Truecaller):** Detect generic spam or robocalls but provide zero local financial intelligence or contextual expense parsing.

### The Differentiator (Why Airtel/Google Doesn't Negate This Project)
Telecom operators (such as Airtel's AI spam filter) operate strictly at the **network/telecom infrastructure level** using traffic metadata, sender frequencies, and network signatures. 

In contrast, this project is a **privacy-first, client-side, on-device financial intelligence system**. Running locally on the user's Android phone, it combines deterministic transaction extraction, expense categorization, personal spending analytics, autopay prediction, and a hybrid scam scoring engine without allowing financial data to leave the device.

---

## 3. System Architecture & Core AI Modules

The system simplifies mobile financial text processing into **5 distinct AI/software modules**:

```
                       [ Incoming SMS / Text ]
                                  │
                       [ Text Preprocessor ]
                                  │
                      [ Feature Extraction ]
                                  │
         ┌────────────────────────┴────────────────────────┐
         ▼                                                 ▼
[ Expense NLP Model ]                             [ Scam/Phishing Model ]
         │                                                 │
[ Transaction Object ]                            [ ML Risk Score ]
         │                                                 │
         └────────────────────────┬────────────────────────┘
                                  ▼
                     [ Hybrid Scam Risk Engine ]
                      (Rules + ML Additive Scoring)
                                  │
                     ┌────────────┴────────────┐
                     ▼                         ▼
            [ Local Hive DB ]            [ Scam Alert ]
                     │
       [ Spending Intelligence Engine ]
                     │
       [ Savings & Autopay Predictions ]
```

### Module Breakdown
1. **Text Preprocessor:** Normalizes SMS text (lowercasing, character cleanup, URL isolation, tokenization) while preserving critical fraud indicators like numbers and suspicious URLs.
2. **Feature Extractor & Regex Engine:** Extracts deterministic transaction data using regular expressions:
   * *Amount* (Regex numerical matching)
   * *Merchant* (Regex pattern / String cleansing)
   * *Bank Name* (Keyword/Shortcode mapping)
   * *Transaction Type* (DEBIT vs. CREDIT detection)
3. **Expense NLP Classifier (TFLite Model 1):** Maps extracted merchant and text tokens into 10–12 standard categories (Food, Shopping, Transport, Bills, Groceries, Travel, Healthcare, Rent, Education, Entertainment, Transfer, Other).
4. **Scam/Smishing Classifier (TFLite Model 2):** Evaluates incoming texts and outputs a probability score classifying the text as `LEGITIMATE`, `SCAM`, or `PHISHING`.
5. **Hybrid Risk Engine & Local Storage:** Combines the ML scam probability with rule-based heuristics (urgency keywords, unverified domain links, OTP requests) to assign a final risk score and store parsed transactions locally inside an encrypted **Hive DB**.

---

## 4. Technical Stack & Implementation Rationale

* **Mobile App Framework:** Flutter (Dart)
  * *Rationale:* Provides official, high-performance support for `tflite_flutter` via Dart FFI and enables native compile-to-code execution for local calculations without JavaScript bridge serialization overhead.
* **Local Database:** `hive` / `hive_flutter`
  * *Rationale:* Lightweight, ultra-fast key-value/object store created specifically for Dart, allowing instant local reads/writes without network calls.
* **On-Device AI Engine:** TensorFlow Lite (`.tflite`)
  * *Rationale:* Allows quantized NLP models to run completely offline on mobile hardware.
* **Android OS Native Bridge:** Native Kotlin `BroadcastReceiver` (`android.provider.Telephony.SMS_RECEIVED`)
  * *Rationale:* Intercepts incoming SMS messages in the background locally on Android 10+.
* **ML Model Training & Quantization Pipeline:** Python (Scikit-Learn, TensorFlow, PyTorch)
  * *Baseline:* TF-IDF vectorization + Logistic Regression / Naïve Bayes.
  * *Advanced:* Quantized INT8 / Float16 TFLite exports.

---

## 5. Identified Research Gap

Commercial apps focus exclusively on **expense tracking** (without scam mitigation) and rely on invasive **cloud uploading**. Telecom operator solutions operate at the **network level** and completely lack access to **individual financial context**. Existing literature treats NLP transaction extraction, smishing detection, edge quantization, and explainability as completely disconnected domains.

**This project bridges the gap** by delivering an integrated, local-first mobile architecture executing deterministic Regex extraction, TFLite NLP categorization, and explainable hybrid scam scoring inside a single Flutter and Hive DB mobile application.

---

## 6. Development Roadmap (6-Phase Plan)

* **Phase 1: Dataset & Label Design (Weeks 1–2)**
  * Curate ~1,000 anonymized Indian bank/UPI SMS strings and phishing/scam texts.
  * Label transactions (`merchant`, `amount`, `bank`, `type`, `category`) and scam texts (`scam_label`, `risk_score`, `reasons`).
* **Phase 2: Baseline ML Models & Quantization (Weeks 3–4)**
  * Train baseline TF-IDF + Logistic Regression models in Python.
  * Export baseline models to `.tflite` format.
* **Phase 3: Native Android Listener & Flutter UI (Weeks 5–6)**
  * Implement Android Kotlin `BroadcastReceiver` to listen for incoming SMS in the background.
  * Build Flutter UI (Dashboard, Expense Breakdown, Scam Warning Cards, Category Graphs).
* **Phase 4: Hybrid Risk Engine & Local Database (Weeks 7–8)**
  * Integrate Hive DB for instant local transaction storage.
  * Implement the hybrid risk scoring pipeline (ML score + heuristic weights).
* **Phase 5: Advanced Features & Upgrades (Weeks 9–12)**
  * Add clean UPI merchant string normalization (e.g., converting `PAYTM*SWIGGY1234@paytm` to `Swiggy`).
  * Add deterministic 28-30 day recurring payment / autopay detection.
* **Phase 6: Benchmarking, Thesis & Demo Mode (Weeks 13–16)**
  * Measure latency (ms), RAM footprint (MB), and F1-score differences between FP32 and INT8 models across physical devices.
  * Build an in-app "Examiner Sandbox / Demo Mode" for live evaluation presentations.

---

## 7. Review II Requirements (October 3, 2026 Deliverables)

As mandated by Zeal College of Engineering and Research (BE ECE Notice):

1. **Target Progress Benchmark:** 30% Progress
   * Curated Indian bank & scam SMS dataset (`dataset.csv`).
   * Working Python Regex parsing script (`baseline_parser.py`) demonstrating amount/merchant extraction.
   * Exported baseline `.tflite` model file.
   * Working 2-screen Flutter UI mockup.
2. **Documentation & Literature Review:**
   * Literature selection and paper review currently in progress.
3. **PowerPoint Presentation (PPT) Structure:**
   * Slide 1: Title, Team Members, Department, Guide Name, College Logo.
   * Slide 2: Abstract & Problem Statement.
   * Slide 3: Motivation, Objectives & Scope.
   * Slide 4: Literature Survey Overview.
   * Slide 5: System Overview & Expected Outcomes.
   * Slide 6: System Architecture (Block Diagram / DFD).
   * Slide 7: Methodology & Development Phases.
   * Slide 8: Hardware/Software Requirements & Cost (₹0 - Open Source).
   * Slide 9: Architecture & Initial Phase of Design (30% Progress Screenshots).
   * Slide 10: Time Duration / Project Timeline (Gantt Chart).
   * Slide 11: Conclusion.

---

## 8. Team Role Division (3 Developers)

* **Developer 1 (ML & Security Lead):** Dataset curation, Python NLP pipelines, TFLite quantization, and rule-based heuristic logic.
* **Developer 2 (Mobile Frontend & Web Lead):** Flutter application screens, chart rendering (`fl_chart`), state management (`Riverpod`/`Provider`), and web export configuration.
* **Developer 3 (Android Native & Database Lead):** Native Kotlin `BroadcastReceiver` bridge for SMS interception, Hive DB schema design, and asynchronous local background tasks.

---

## 9. Live Evaluation Strategy ("Examiner Sandbox")

To eliminate live network delays or carrier SMS filtering issues during project viva evaluations, the app includes a dedicated **"Demo Mode / Synthetic SMS Injector"**:
* `[ Inject SBI UPI Debit SMS ]` $\rightarrow$ Demonstrates instant Regex parsing, merchant categorization, and Hive DB graph updates.
* `[ Inject Electricity KYC Phishing SMS ]` $\rightarrow$ Demonstrates instant high-risk warning alerts and explainable risk breakdown reasons.
* `[ Inject Autopay Alert SMS ]` $\rightarrow$ Demonstrates recurring payment pattern detection.