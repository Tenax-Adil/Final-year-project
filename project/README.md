# Privacy-Preserving On-Device Financial Intelligence & Hybrid Smishing Detection System
**Institution:** Zeal College of Engineering and Research, Pune  
**Department:** Electronics and Computer Engineering (ECE)  
**Academic Year:** 2026–2027 | BE Final Year Capstone Project  

---

## Project Structure
```
project/
├── ai_engine/                         # AI, NLP, TFLite & Algorithmic Subsystem
│   ├── dataset/
│   │   ├── indian_sms_dataset.csv     # 1,200 labeled Indian SMS dataset (Debits, Credits, OTPs, Smishing)
│   │   └── create_dataset.py          # Dataset generator script
│   ├── models/
│   │   ├── smishing_classifier_quantized.tflite # 67.62 KB INT8 Quantized Mobile Model
│   │   └── vocab.json                 # 2,500-token mobile tokenizer vocabulary
│   ├── regex_engine/
│   │   ├── expense_parser.py          # Deterministic Indian banking regex parser (< 0.5 ms)
│   │   └── test_parser.py             # Parser unit test suite
│   ├── risk_engine/
│   │   ├── url_heuristics.py          # TLD, raw IP, and domain spoofing analyzer
│   │   ├── sender_whitelist.py        # TRAI sender ID format validator
│   │   ├── tflite_predictor.py        # On-device TFLite inference wrapper
│   │   ├── risk_scorer.py             # Additive risk aggregator (w1*R_regex + w2*R_URL + w3*R_NLP)
│   │   └── test_risk.py               # Risk engine unit test suite
│   ├── train_and_export_tflite.py     # End-to-end model training & TFLite quantization pipeline
│   ├── run_engine_demo.py             # Master dual-engine demonstration CLI
│   └── venv/                          # Isolated Python 3.11 virtual environment
├── docs/
│   └── AI_INTEGRATION_GUIDE.md        # Comprehensive Flutter & Android integration instructions
└── README.md
```

---

## Quickstart: Run Review II Demo
To run the live demonstration:
```bash
cd "/home/adil/final year project/project/ai_engine"
./venv/bin/python run_engine_demo.py
```
