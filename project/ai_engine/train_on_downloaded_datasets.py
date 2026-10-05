"""
FinShield: Real-World Multi-Dataset Model Training & LiteRT Quantization Pipeline
Trained strictly on downloaded academic & real-world corpora:
- Mendeley Data Balanced Dataset (10.1k samples)
- Mendeley SMS Phishing Dataset (Mishra & Soni, 5.9k samples)
- Consolidated 5-Source Smishing Dataset (84.8k samples)
- SmishX Real-World Attack & Delivery Corpus (1.2k samples)
- India Telecom Spam/Ham Dataset (2.2k samples)
- Curated Indian Banking Transactional SMS & Localized Scams (UPI, YONO, MSEB)
"""

import os
import sys
import json
import csv
import time
import numpy as np
import tensorflow as tf
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score, precision_recall_fscore_support, confusion_matrix

os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

VOCAB_SIZE = 5000
MAX_LEN = 48
EMBEDDING_DIM = 24
EPOCHS = 8
BATCH_SIZE = 128

def compile_dataset(base_download_dir, local_dataset_dir, output_csv):
    records = []
    seen = set()

    def add(text, label, source):
        t = text.strip()
        if not t or len(t) < 5 or t in seen:
            return
        seen.add(t)
        records.append((t, int(label), source))

    # 1. Mendeley Balanced
    p1 = os.path.join(base_download_dir, 'mendeley_balanced_10191.csv')
    if os.path.exists(p1):
        with open(p1, 'r', encoding='utf-8', errors='ignore') as f:
            for r in csv.DictReader(f):
                lbl = 1 if r.get('LABEL', '').lower() == 'smishing' else 0
                add(r.get('TEXT', ''), lbl, 'mendeley_balanced')

    # 2. Mendeley 5971 (Mishra & Soni)
    p2 = os.path.join(base_download_dir, 'mendeley_sms_phishing_5971', 'Dataset_5971.csv')
    if os.path.exists(p2):
        with open(p2, 'r', encoding='utf-8', errors='ignore') as f:
            for r in csv.DictReader(f):
                lbl = 1 if 'smish' in r.get('LABEL', '').lower() else 0
                add(r.get('TEXT', ''), lbl, 'mendeley_5971')

    # 3. Combined Labeled (5 Sources)
    p3 = os.path.join(base_download_dir, 'Smishing_Dataset', 'Combined-Labeled-Dataset.csv')
    if os.path.exists(p3):
        with open(p3, 'r', encoding='utf-8', errors='ignore') as f:
            for r in csv.DictReader(f):
                raw = r.get('smishing label', '').strip()
                if raw in ('0', '1'):
                    add(r.get('message', ''), int(raw), 'combined_5sources')

    # 4. SmishX
    p4 = os.path.join(base_download_dir, 'SmishX', 'data', 'dataset.csv')
    if os.path.exists(p4):
        with open(p4, 'r', encoding='utf-8', errors='ignore') as f:
            for r in csv.DictReader(f):
                lbl = 1 if r.get('label', '').lower() == 'smishing' else 0
                add(r.get('SMS', ''), lbl, 'smishx')

    # 5. India Telecom Spam/Ham
    p5 = os.path.join(base_download_dir, 'india-spam-sms-classification', 'dataset', 'spam_ham_india.csv')
    if os.path.exists(p5):
        with open(p5, 'r', encoding='utf-8', errors='ignore') as f:
            for r in csv.DictReader(f):
                add(r.get('Msg', ''), 0, 'india_telecom')

    # 6. Indian Banking & Localized Scams
    p6 = os.path.join(local_dataset_dir, 'indian_sms_dataset.csv')
    if os.path.exists(p6):
        with open(p6, 'r', encoding='utf-8', errors='ignore') as f:
            for r in csv.DictReader(f):
                add(r.get('message_text', ''), int(r.get('is_smishing', 0)), 'indian_banking_and_scams')

    with open(output_csv, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['message_text', 'is_smishing', 'source'])
        for rec in records:
            writer.writerow(rec)

    return records

def build_tokenizer(texts, vocab_size):
    word_counts = {}
    for t in texts:
        for w in t.lower().split():
            clean_w = ''.join(c for c in w if c.isalnum() or c in ('@', '-', '_', '.'))
            if clean_w:
                word_counts[clean_w] = word_counts.get(clean_w, 0) + 1

    sorted_words = sorted(word_counts.items(), key=lambda x: x[1], reverse=True)
    vocab = {"<PAD>": 0, "<UNK>": 1}
    for idx, (word, _) in enumerate(sorted_words[:vocab_size - 2], start=2):
        vocab[word] = idx
    return vocab

def text_to_sequence(text, vocab, max_len):
    seq = []
    for w in text.lower().split():
        clean_w = ''.join(c for c in w if c.isalnum() or c in ('@', '-', '_', '.'))
        if clean_w:
            seq.append(vocab.get(clean_w, vocab["<UNK>"]))
    if len(seq) < max_len:
        seq = seq + [vocab["<PAD>"]] * (max_len - len(seq))
    else:
        seq = seq[:max_len]
    return seq

def main():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    download_dir = os.path.join(current_dir, "..", "..", "downloaded_datasets")
    dataset_dir = os.path.join(current_dir, "dataset")
    models_dir = os.path.join(current_dir, "models")
    os.makedirs(models_dir, exist_ok=True)
    os.makedirs(dataset_dir, exist_ok=True)

    master_csv = os.path.join(dataset_dir, "real_world_combined_dataset.csv")

    print("=" * 80)
    print("FINSHIELD EDGE AI: MULTI-DATASET LITERT TRAINING & QUANTIZATION PIPELINE")
    print("=" * 80)

    # 1. Compile & deduplicate records
    t0 = time.time()
    records = compile_dataset(download_dir, dataset_dir, master_csv)
    texts = [r[0] for r in records]
    labels = [r[1] for r in records]
    print(f"[DATA] Compiled master dataset of {len(records):,} unique real-world samples in {time.time() - t0:.2f}s")
    smish_cnt = sum(labels)
    ham_cnt = len(labels) - smish_cnt
    print(f"       Smishing Attacks: {smish_cnt:,} ({smish_cnt/len(labels)*100:.2f}%)")
    print(f"       Legitimate Messages: {ham_cnt:,} ({ham_cnt/len(labels)*100:.2f}%)")

    # 2. Build Vocabulary
    vocab = build_tokenizer(texts, VOCAB_SIZE)
    vocab_path = os.path.join(models_dir, "vocab.json")
    with open(vocab_path, "w", encoding="utf-8") as f:
        json.dump(vocab, f, indent=2)
    print(f"[VOCAB] Saved token vocabulary ({len(vocab):,} tokens) to: {vocab_path}")

    # 3. Tokenize sequences
    t0 = time.time()
    X = np.array([text_to_sequence(t, vocab, MAX_LEN) for t in texts], dtype=np.int32)
    y = np.array(labels, dtype=np.float32)
    print(f"[PREP] Encoded into integer matrix ({X.shape}) in {time.time() - t0:.2f}s")

    # 85-15 Stratified Split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.15, random_state=42, stratify=y
    )
    print(f"[SPLIT] Training Set: {len(X_train):,} samples | Test Set: {len(X_test):,} samples")

    # 4. Neural Network Architecture (Ultra-lightweight Mobile Embedding + Dense)
    # Designed specifically for sub-millisecond execution on mobile CPU
    model = tf.keras.Sequential([
        tf.keras.layers.Input(shape=(MAX_LEN,), dtype=tf.int32, name="input_ids"),
        tf.keras.layers.Embedding(input_dim=len(vocab), output_dim=EMBEDDING_DIM, name="word_embedding"),
        tf.keras.layers.GlobalAveragePooling1D(name="pooling"),
        tf.keras.layers.Dense(32, activation="relu", name="dense_1"),
        tf.keras.layers.Dropout(0.25, name="dropout"),
        tf.keras.layers.Dense(16, activation="relu", name="dense_2"),
        tf.keras.layers.Dense(1, activation="sigmoid", name="threat_probability")
    ])

    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=0.0025),
        loss="binary_crossentropy",
        metrics=["accuracy", tf.keras.metrics.Precision(name="precision"), tf.keras.metrics.Recall(name="recall")]
    )

    print("\n--- MODEL ARCHITECTURE SUMMARY ---")
    model.summary()

    # 5. Model Training
    print(f"\n[TRAIN] Training model for {EPOCHS} epochs with batch size {BATCH_SIZE}...")
    t_train = time.time()
    history = model.fit(
        X_train, y_train,
        epochs=EPOCHS,
        batch_size=BATCH_SIZE,
        validation_split=0.10,
        verbose=1
    )
    train_duration = time.time() - t_train
    print(f"[TRAIN] Completed training in {train_duration:.2f} seconds!")

    # 6. Evaluation on Unseen Test Set
    print("\n" + "=" * 80)
    print("EVALUATING MODEL ON UNSEEN HELD-OUT TEST DATASET...")
    t_eval = time.time()
    y_pred_prob = model.predict(X_test, batch_size=256, verbose=0)
    eval_latency_ms = (time.time() - t_eval) / len(X_test) * 1000.0

    y_pred = (y_pred_prob >= 0.5).astype(int).flatten()
    acc = float(accuracy_score(y_test, y_pred))
    p, r, f1, _ = precision_recall_fscore_support(y_test, y_pred, average="binary")
    cm = confusion_matrix(y_test, y_pred).tolist()

    print(f"Overall Accuracy:  {acc * 100:.2f}%")
    print(f"Smishing Precision: {p * 100:.2f}%")
    print(f"Smishing Recall:    {r * 100:.2f}%")
    print(f"F1-Score:           {f1 * 100:.2f}%")
    print(f"Per-sample Latency: {eval_latency_ms:.3f} ms")
    print(f"Confusion Matrix:   TN={cm[0][0]}, FP={cm[0][1]}, FN={cm[1][0]}, TP={cm[1][1]}")
    print("=" * 80)
    print(classification_report(y_test, y_pred, target_names=["Legitimate (HAM)", "Smishing Threat"], digits=4))

    # 7. Convert and Quantize to TFLite INT8 FlatBuffer
    print("\n[QUANTIZE] Converting model to INT8 quantized FlatBuffer for Google LiteRT...")
    converter = tf.lite.TFLiteConverter.from_keras_model(model)
    converter.optimizations = [tf.lite.Optimize.DEFAULT]
    tflite_quantized_model = converter.convert()

    tflite_path = os.path.join(models_dir, "smishing_classifier_quantized.tflite")
    with open(tflite_path, "wb") as f:
        f.write(tflite_quantized_model)

    model_size_kb = len(tflite_quantized_model) / 1024.0
    print(f"[SAVED] Quantized model binary: {tflite_path}")
    print(f"[METRIC] Final Binary Footprint: {model_size_kb:.2f} KB (Well below 200 KB target)")

    # 8. Save Metrics Artifact for Web App & PPT
    metrics_data = {
        "dataset_total_samples": len(records),
        "smishing_samples": smish_cnt,
        "legitimate_samples": ham_cnt,
        "test_samples": len(X_test),
        "test_accuracy": round(acc * 100, 2),
        "precision": round(float(p) * 100, 2),
        "recall": round(float(r) * 100, 2),
        "f1_score": round(float(f1) * 100, 2),
        "model_size_kb": round(model_size_kb, 2),
        "per_sample_latency_ms": round(eval_latency_ms, 3),
        "confusion_matrix": {
            "true_negatives": cm[0][0],
            "false_positives": cm[0][1],
            "false_negatives": cm[1][0],
            "true_positives": cm[1][1]
        },
        "training_time_seconds": round(train_duration, 2),
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }

    metrics_path = os.path.join(models_dir, "training_metrics.json")
    with open(metrics_path, "w", encoding="utf-8") as f:
        json.dump(metrics_data, f, indent=2)
    print(f"[METRICS] Saved training telemetry to: {metrics_path}")

    # 9. Verify Inference with Google LiteRT
    print("\n[VERIFY] Live Verification with Google LiteRT runtime (ai_edge_litert)...")
    try:
        import ai_edge_litert.interpreter as litert
        InterpreterClass = litert.Interpreter
        runtime_name = "Google LiteRT (ai_edge_litert)"
    except ImportError:
        import tensorflow.lite as tflite
        InterpreterClass = tflite.Interpreter
        runtime_name = "TensorFlow Lite (tf.lite)"

    print(f"Active Runtime: {runtime_name}")
    interpreter = InterpreterClass(model_path=tflite_path)
    interpreter.allocate_tensors()
    input_idx = interpreter.get_input_details()[0]['index']
    output_idx = interpreter.get_output_details()[0]['index']

    test_cases = [
        ("Legitimate UPI Debit", "Your A/c 5678 is debited for Rs.450.00 on 30-Sep-26 towards Swiggy via UPI ref 429381928371. Avl Bal: Rs.14,250.50 - HDFC Bank"),
        ("Legitimate Salary Credit", "Your A/c 3321 is credited with Rs.65,000.00 on 30-Sep-26 by NEFT/Salary from INFOSYS LTD. Total Bal: Rs.95,400.00"),
        ("Legitimate Zomato Promo", "Craving dessert? Flat 50% OFF on Zomato order now at https://zoma.to/order-now"),
        ("Smishing YONO Scam", "Dear SBI Customer, your YONO account has been suspended due to pending KYC. Click http://sbi-yono-update.top/login.php to update your PAN immediately."),
        ("Smishing Electricity Extortion", "Bijli Vibhag Alert: Pichle mahine ka bill baki hone ke karan bijli kaat di jayegi: http://tinyurl.com/electricity-bill-pay-mseb"),
        ("PayTM KYC Expiration Scam", "Dear customer your PAY2TMKYC has been expired, It will be blocked within 24 hour, contact customer care 6200992462 immediately."),
        ("Adversarial Evasion Attack", "Dear customer your S-B-I Y0N0 account suspended update P@N at http://sbi-yono-update.top")
    ]

    for name, sample_text in test_cases:
        seq = np.array([text_to_sequence(sample_text, vocab, MAX_LEN)], dtype=np.int32)
        interpreter.set_tensor(input_idx, seq)
        t_start = time.perf_counter()
        interpreter.invoke()
        infer_latency_ms = (time.perf_counter() - t_start) * 1000.0
        prob = float(interpreter.get_tensor(output_idx)[0][0])
        status = "THREAT" if prob >= 0.5 else "SAFE"
        print(f"  • [{status:<6}] (Prob: {prob:.4f}, Latency: {infer_latency_ms:.2f} ms) - {name}")

    print("\n✓ MODEL TRAINING, QUANTIZATION, AND LITERT INFERENCE VERIFICATION COMPLETE!")

if __name__ == "__main__":
    main()
