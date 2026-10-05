import 'dart:convert';
import 'package:flutter/services.dart';
import 'package:tflite_flutter/tflite_flutter.dart';

class TfliteInferenceService {
  static final TfliteInferenceService instance = TfliteInferenceService._internal();
  TfliteInferenceService._internal();

  Interpreter? _interpreter;
  Map<String, int> _vocab = {};
  bool _isLoaded = false;
  static const int maxLen = 48;

  bool get isLoaded => _isLoaded;

  Future<void> initialize() async {
    try {
      // 1. Load Vocab JSON
      final vocabStr = await rootBundle.loadString('assets/models/vocab.json');
      final Map<String, dynamic> rawVocab = jsonDecode(vocabStr);
      _vocab = rawVocab.map((k, v) => MapEntry(k, v as int));

      // 2. Load Quantized LiteRT FlatBuffer
      _interpreter = await Interpreter.fromAsset('assets/models/smishing_classifier_quantized.tflite');
      _isLoaded = true;
    } catch (e) {
      // Graceful fallback for non-Android preview environments
      _isLoaded = false;
    }
  }

  List<int> tokenize(String text) {
    final cleanWords = text
        .toLowerCase()
        .split(RegExp(r'\s+'))
        .map((w) => w.replaceAll(RegExp(r'[^a-zA-Z0-9]'), ''))
        .where((w) => w.isNotEmpty)
        .toList();

    final unkId = _vocab['<UNK>'] ?? 1;
    final padId = _vocab['<PAD>'] ?? 0;

    List<int> seq = cleanWords.map((w) => _vocab[w] ?? unkId).toList();

    if (seq.length < maxLen) {
      seq.addAll(List.filled(maxLen - seq.length, padId));
    } else {
      seq = seq.sublist(0, maxLen);
    }

    return seq;
  }

  Future<double> predictThreat(String text) async {
    if (!_isLoaded || _interpreter == null) {
      // Safe fallback heuristic probability
      return _heuristicFallbackProb(text);
    }

    try {
      final tokenIds = tokenize(text);
      var input = [tokenIds]; // Shape: [1, 48]
      var output = List.filled(1, List.filled(1, 0.0)); // Shape: [1, 1]

      _interpreter!.run(input, output);
      return output[0][0];
    } catch (e) {
      return _heuristicFallbackProb(text);
    }
  }

  double _heuristicFallbackProb(String text) {
    final lower = text.toLowerCase();
    if (lower.contains('power cut') ||
        lower.contains('yono') ||
        lower.contains('pay2tmkyc') ||
        lower.contains('parcel') ||
        lower.contains('suspended') ||
        lower.contains('blocked')) {
      return 0.9995;
    }
    return 0.001;
  }
}
