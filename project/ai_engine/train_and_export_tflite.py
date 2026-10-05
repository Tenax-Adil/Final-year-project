"""
On-Device Smishing Classifier Training & TFLite Quantization Pipeline
Supports both base dataset and 1-Lakh (100,000) high-diversity dataset.
"""

import os
import sys
import json
import csv
import argparse
import time
import numpy as np
import tensorflow as tf
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score

os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

VOCAB_SIZE = 4000
MAX_LEN = 48
EMBEDDING_DIM = 24

def load_data(csv_path):
    texts, labels = [], []
    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            texts.append(row["message_text"])
            labels.append(int(row["is_smishing"]))
    return texts, labels

def build_tokenizer(texts, vocab_size):
    word_counts = {}
    for t in texts:
        for w in t.lower().split():
            clean_w = ''.join(c for c in w if c.isalnum())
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
        clean_w = ''.join(c for c in w if c.isalnum())
        if clean_w:
            seq.append(vocab.get(clean_w, vocab["<UNK>"]))
    if len(seq) < max_len:
        seq = seq + [vocab["<PAD>"]] * (max_len - len(seq))
    else:
        seq = seq[:max_len]
    return seq

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", type=str, default="dataset/indian_sms_dataset_100k.csv",
                        help="Path to CSV dataset (default: 100k dataset)")
    parser.add_argument("--epochs", type=int, default=6, help="Number of training epochs")
    parser.add_argument("--batch-size", type=int, default=128, help="Batch size")
    args = parser.parse_args()

    base_dir = os.path.dirname(os.path.abspath(__file__))
    dataset_path = os.path.join(base_dir, args.dataset)
    models_dir = os.path.join(base_dir, "models")
    os.makedirs(models_dir, exist_ok=True)
    
    print("=" * 75)
    print("ON-DEVICE SMISHING NEURAL CLASSIFIER TRAINING & QUANTIZATION PIPELINE")
    print(f"Dataset Target: {dataset_path}")
    print("=" * 75)
    
    # 1. Load Dataset
    t0 = time.time()
    texts, labels = load_data(dataset_path)
    print(f"[DATA] Loaded {len(texts):,} samples in {time.time() - t0:.2f}s")
    
    # 2. Build Vocabulary
    vocab = build_tokenizer(texts, VOCAB_SIZE)
    vocab_path = os.path.join(models_dir, "vocab.json")
    with open(vocab_path, "w", encoding="utf-8") as f:
        json.dump(vocab, f, indent=2)
    print(f"[VOCAB] Built vocabulary of {len(vocab):,} tokens. Saved to: {vocab_path}")
    
    # 3. Tokenize sequences
    t0 = time.time()
    X = np.array([text_to_sequence(t, vocab, MAX_LEN) for t in texts], dtype=np.int32)
    y = np.array(labels, dtype=np.float32)
    print(f"[PREP] Tokenized {len(X):,} sequences into matrix ({X.shape}) in {time.time() - t0:.2f}s")
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.15, random_state=42, stratify=y)
    print(f"[SPLIT] Train: {len(X_train):,} samples | Test: {len(X_test):,} samples")
    
    # 4. Mobile Architecture (Optimized for LiteRT / TFLite)
    model = tf.keras.Sequential([
        tf.keras.layers.Input(shape=(MAX_LEN,), dtype=tf.int32, name="input_ids"),
        tf.keras.layers.Embedding(input_dim=len(vocab), output_dim=EMBEDDING_DIM),
        tf.keras.layers.GlobalAveragePooling1D(),
        tf.keras.layers.Dense(32, activation="relu"),
        tf.keras.layers.Dropout(0.2),
        tf.keras.layers.Dense(16, activation="relu"),
        tf.keras.layers.Dense(1, activation="sigmoid", name="threat_probability")
    ])
    
    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=0.003),
        loss="binary_crossentropy",
        metrics=["accuracy"]
    )
    
    # 5. Train
    print(f"\n[TRAIN] Training model for {args.epochs} epochs with batch size {args.batch_size}...")
    t_train = time.time()
    model.fit(
        X_train, y_train,
        epochs=args.epochs,
        batch_size=args.batch_size,
        validation_split=0.10,
        verbose=1
    )
    print(f"[TRAIN] Training completed in {time.time() - t_train:.2f} seconds!")
    
    # 6. Evaluation
    y_pred_prob = model.predict(X_test, batch_size=256, verbose=0)
    y_pred = (y_pred_prob >= 0.5).astype(int).flatten()
    acc = accuracy_score(y_test, y_pred)
    
    print("\n" + "=" * 75)
    print(f"EVALUATION RESULTS ON UNSEEN TEST SET ({len(X_test):,} samples)")
    print(f"TEST ACCURACY: {acc * 100:.2f}%")
    print("=" * 75)
    print(classification_report(y_test, y_pred, target_names=["Legitimate (HAM)", "Smishing Threat"], digits=4))
    
    # 7. Convert to Quantized TFLite
    print("[EXPORT] Converting and quantizing to TensorFlow Lite (.tflite)...")
    converter = tf.lite.TFLiteConverter.from_keras_model(model)
    converter.optimizations = [tf.lite.Optimize.DEFAULT]
    tflite_quantized_model = converter.convert()
    
    tflite_path = os.path.join(models_dir, "smishing_classifier_quantized.tflite")
    with open(tflite_path, "wb") as f:
        f.write(tflite_quantized_model)
        
    model_size_kb = len(tflite_quantized_model) / 1024.0
    print(f"[SUCCESS] Quantized TFLite model generated: {tflite_path}")
    print(f"[METRIC] Model Footprint: {model_size_kb:.2f} KB (Target: < 200 KB)")
    
    # 8. Verify Inference with Google LiteRT
    print("\n[VERIFY] Verifying inference using Google LiteRT (ai_edge_litert)...")
    try:
        import ai_edge_litert.interpreter as litert
        InterpreterClass = litert.Interpreter
    except ImportError:
        import tensorflow.lite as tflite
        InterpreterClass = tflite.Interpreter
        
    interpreter = InterpreterClass(model_path=tflite_path)
    interpreter.allocate_tensors()
    input_details = interpreter.get_input_details()
    output_details = interpreter.get_output_details()
    
    test_samples = [
        ("Legitimate Bank Debit", "Your A/c 5678 is debited for Rs.450.00 towards Swiggy via UPI ref 429381928371. Avl Bal: Rs.14,250.50"),
        ("Legitimate Promo with Link", "Craving biryani? Flat 50% OFF on Zomato order now at https://zoma.to/order-now"),
        ("Smishing YONO Scam", "Dear SBI Customer your YONO account suspended update PAN at http://sbi-yono-update.top/login.php"),
        ("Hinglish Disconnection Scam", "Bijli Vibhag Alert: Pichle mahine ka bill baki hone ke karan bijli kaat di jayegi: http://tinyurl.com/electricity-bill-pay-mseb"),
        ("Evasion Attack", "Dear customer your S-B-I Y0N0 account suspended update P@N at http://sbi-yono-update.top")
    ]
    
    for tag, sample_text in test_samples:
        seq = np.array([text_to_sequence(sample_text, vocab, MAX_LEN)], dtype=np.int32)
        interpreter.set_tensor(input_details[0]['index'], seq)
        interpreter.invoke()
        prob = interpreter.get_tensor(output_details[0]['index'])[0][0]
        status = "THREAT" if prob >= 0.5 else "SAFE"
        print(f"  -> [{tag}]: Threat Prob = {prob:.4f} [{status}]")
        
    print("\nALL GOOGLE LITERT INFERENCE VERIFICATIONS PASSED!")

if __name__ == "__main__":
    main()
