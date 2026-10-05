"""
Google LiteRT (formerly TFLite) On-Device Model Inference Wrapper
Under Google AI Edge, TensorFlow Lite evolved into LiteRT (Lite Runtime).
Loads smishing_classifier_quantized.tflite and vocab.json to predict threat probability.
Compatible with both modern Google LiteRT and classic TFLite runtimes.
"""

import os
import json
import numpy as np

# Prioritize Google's modern LiteRT runtime, with seamless TFLite fallback
try:
    import ai_edge_litert.interpreter as litert
    InterpreterClass = litert.Interpreter
    RUNTIME_ENGINE = "Google LiteRT (ai_edge_litert)"
except ImportError:
    try:
        import tensorflow.lite as tflite
        InterpreterClass = tflite.Interpreter
        RUNTIME_ENGINE = "TensorFlow Lite (tf.lite)"
    except ImportError:
        InterpreterClass = None
        RUNTIME_ENGINE = "None"

class LiteRTSmishingPredictor:
    def __init__(self, model_path: str = None, vocab_path: str = None, max_len: int = 48):
        current_dir = os.path.dirname(os.path.abspath(__file__))
        if model_path is None:
            model_path = os.path.join(current_dir, "..", "models", "smishing_classifier_quantized.tflite")
        if vocab_path is None:
            vocab_path = os.path.join(current_dir, "..", "models", "vocab.json")
            
        self.max_len = max_len
        self.model_path = os.path.abspath(model_path)
        self.vocab_path = os.path.abspath(vocab_path)
        self.runtime_engine = RUNTIME_ENGINE
        
        with open(self.vocab_path, "r", encoding="utf-8") as f:
            self.vocab = json.load(f)
            
        if InterpreterClass is None:
            raise RuntimeError("Neither ai_edge_litert nor tensorflow.lite is installed.")
            
        self.interpreter = InterpreterClass(model_path=self.model_path)
        self.interpreter.allocate_tensors()
        self.input_details = self.interpreter.get_input_details()
        self.output_details = self.interpreter.get_output_details()

    def _tokenize(self, text: str):
        words = [''.join(c for c in w if c.isalnum()) for w in text.lower().split()]
        seq = [self.vocab.get(w, self.vocab.get("<UNK>", 1)) for w in words if w]
        pad_id = self.vocab.get("<PAD>", 0)
        if len(seq) < self.max_len:
            seq = seq + [pad_id] * (self.max_len - len(seq))
        else:
            seq = seq[:self.max_len]
        return np.array([seq], dtype=np.int32)

    def predict(self, text: str) -> float:
        input_tensor = self._tokenize(text)
        self.interpreter.set_tensor(self.input_details[0]['index'], input_tensor)
        self.interpreter.invoke()
        output = self.interpreter.get_tensor(self.output_details[0]['index'])
        return float(output[0][0])

# Backward compatibility alias
TFLiteSmishingPredictor = LiteRTSmishingPredictor
