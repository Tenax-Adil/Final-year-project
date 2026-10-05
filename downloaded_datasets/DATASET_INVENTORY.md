# FinShield: Downloaded Research Datasets Inventory
**Storage Directory:** `/home/adil/final year project/downloaded_datasets/`

---

## 1. Smishing & Cybersecurity Datasets

### A. Mendeley Balanced Spam & Smishing Dataset (10,191 Samples)
- **File:** `mendeley_balanced_10191.csv`
- **Rows:** 10,192
- **Features:** `LABEL`, `TEXT`, `URL`, `EMAIL`, `PHONE`
- **Citation:** Mendeley Data, DOI: [10.17632/vmg875v4xs.1](https://doi.org/10.17632/vmg875v4xs.1)
- **Highlight:** Perfectly balanced (equal split of ham, spam, and smishing) with URL, email, and phone flags. Contains real Indian PayTM/banking KYC scams.

### B. Mendeley SMS Phishing Dataset (Mishra & Soni, 5,971 Samples)
- **File:** `mendeley_sms_phishing_5971/Dataset_5971.csv`
- **Rows:** 5,972
- **Features:** `LABEL`, `TEXT`, `URL`, `EMAIL`, `PHONE`
- **Citation:** Mendeley Data, DOI: [10.17632/f45bkkt8pr.1](https://doi.org/10.17632/f45bkkt8pr.1)
- **Highlight:** Standard academic benchmark from Jaypee Institute of Information Technology, frequently cited in IEEE papers.

### C. Combined Labeled Smishing Dataset (84,881 Samples)
- **File:** `Smishing_Dataset/Combined-Labeled-Dataset.csv`
- **Rows:** 84,881
- **Features:** `message`, `spam label`, `smishing label`
- **Highlight:** Mega-corpus merging 5 distinct public smishing research collections.

### D. IMC25 Research Smishing Dataset (48,735 Samples)
- **File:** `Smishing-Dataset-IMC25/dataset/final_dataset_output.csv`
- **Rows:** 48,735
- **Features:** `time`, `sender_id`, `telephone_number_type`, `original_network_name`, `text`, `target`
- **Highlight:** Network measurement study capturing live SMS phishing campaigns with sender metadata.

### E. SmishX Explainable Dataset (1,789 Samples)
- **File:** `SmishX/data/dataset.csv`
- **Rows:** 1,789
- **Features:** `SMS`, `label`, `if_URL`, `if_phone`, `if_email`
- **Highlight:** Real-world smishing lures and delivery alerts including Indian services (Swiggy, Amazon delivery).

---

## 2. Indian Telecom & Spam Datasets

### A. India Spam SMS Telecom Classification (2,268 Samples)
- **File:** `india-spam-sms-classification/dataset/spam_ham_india.csv`
- **Rows:** 2,268
- **Features:** `Msg`, `Label`
- **Highlight:** Real Indian mobile telecom messages (promotional spam vs transactional ham).

### B. UCI SMS Spam Benchmark Collection (5,574 Samples)
- **File:** `uci_sms_spam_collection/SMSSpamCollection`
- **Rows:** 5,574
- **Format:** Tab-separated (`ham`/`spam` \t `text`)
- **Highlight:** The universal global baseline for spam/smishing classification.

---

## 3. Transactional & Banking SMS Parsing Engine

### A. Transaction SMS Parser Engine & Test Cases
- **Directory:** `transaction-sms-parser/`
- **Test Cases:** `transaction-sms-parser/tests/testCases.example.xlsx`
- **Rule Modules:** `src/library/account.ts`, `balance.ts`, `merchant.ts`, `engine.ts`
- **Highlight:** Deterministic regex parsing rules and test fixtures for Indian banks (SBI, HDFC, ICICI, Axis, Kotak, UPI).

---

## 4. Workspace Curated Datasets (Pre-Existing)
- **`project/ai_engine/dataset/indian_sms_dataset_100k.csv`** (100,000 rows, 17.07 MB)
- **`project/ai_engine/dataset/indian_sms_dataset.csv`** (Curated Indian banking & smishing vectors)

---
**Total Extracted Public Records:** > 159,000 rows  
**Grand Total with Workspace Corpus:** > 259,000 rows
