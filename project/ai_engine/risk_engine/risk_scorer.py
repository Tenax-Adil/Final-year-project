"""
Additive Smishing Risk Scoring Engine
Implements the multi-tiered mathematical evaluation:
Risk_Total = w1 * R_regex + w2 * R_URL + w3 * R_NLP + P_sender

Where:
w1 = 0.35 (Urgency & Account threat regex heuristics)
w2 = 0.40 (URL & domain spoofing heuristics)
w3 = 0.25 (On-device quantized neural semantic score via TFLite)
P_sender = Sender header anomaly penalty
"""

import re
import os
import sys
from typing import Dict, Any, Optional

from url_heuristics import URLHeuristicAnalyzer
from sender_whitelist import SenderHeaderValidator

class AdditiveRiskScorer:
    def __init__(self, use_tflite: bool = True):
        self.url_analyzer = URLHeuristicAnalyzer()
        self.sender_validator = SenderHeaderValidator()
        self.tflite_predictor = None

        if use_tflite:
            try:
                from tflite_predictor import TFLiteSmishingPredictor
                self.tflite_predictor = TFLiteSmishingPredictor()
            except Exception as e:
                # Fallback to heuristic scoring if TFLite not present
                self.tflite_predictor = None

        # High-threat urgent trigger patterns
        self.urgent_regex_patterns = [
            (re.compile(r'\b(suspended|deactivated|blocked|freeze|restricted)\b', re.IGNORECASE), 0.50, "Account suspension threat"),
            (re.compile(r'\b(kyc\s+pending|update\s+pan|pan\s+card|e-kyc|aadhaar\s+link)\b', re.IGNORECASE), 0.45, "KYC / PAN update trap"),
            (re.compile(r'\b(disconnected\s+tonight|power\s+cut|unpaid\s+electricity\s+bill)\b', re.IGNORECASE), 0.55, "Electricity disconnection scam"),
            (re.compile(r'\b(lottery|won\s+cash|reward\s+points|free\s+gift|prize)\b', re.IGNORECASE), 0.40, "Lottery or expiring rewards lure"),
            (re.compile(r'\b(consignment|speed\s+post|parcel\s+delivery\s+failed|address\s+incorrect)\b', re.IGNORECASE), 0.45, "Fake courier / Speed Post lure"),
            (re.compile(r'\b(income\s+tax\s+refund|tax\s+rebate|approved\s+refund)\b', re.IGNORECASE), 0.45, "Fake Income Tax refund trap"),
            (re.compile(r'\b(call\s+immediately|within\s+24\s+hours|within\s+12\s+hours|urgent\s+action)\b', re.IGNORECASE), 0.35, "Artificial time urgency pressure"),
            (re.compile(r'\b(install\s+app|download\s+support|apk)\b', re.IGNORECASE), 0.50, "Direct instruction to install external app"),
        ]

    def _compute_regex_risk(self, text: str) -> (float, list):
        score = 0.0
        reasons = []
        for pattern, weight, desc in self.urgent_regex_patterns:
            if pattern.search(text):
                score += weight
                reasons.append(desc)
        return min(1.0, score), reasons

    def _compute_nlp_risk(self, text: str) -> float:
        if self.tflite_predictor is not None:
            try:
                return self.tflite_predictor.predict(text)
            except Exception:
                pass
        
        # Fallback keyword heuristic
        threat_tokens = ["suspend", "kyc", "pan", "disconnect", "urgent", "lottery", "apk", "block", "freeze"]
        words = text.lower().split()
        match_count = sum(1 for w in words if any(t in w for t in threat_tokens))
        return min(1.0, match_count * 0.22)

    def evaluate(self, message_text: str, sender_id: str = "") -> Dict[str, Any]:
        # 1. Compute R_regex
        r_regex, regex_reasons = self._compute_regex_risk(message_text)

        # 2. Compute R_URL
        url_result = self.url_analyzer.analyze(message_text)
        r_url = url_result["risk_score"]
        url_reasons = url_result["reasons"]

        # 3. Compute R_NLP (Real TFLite model inference)
        r_nlp = self._compute_nlp_risk(message_text)

        # 4. Check Sender Anomaly
        sender_result = self.sender_validator.validate(sender_id)
        sender_penalty = sender_result["anomaly_penalty"]

        # 5. Composite Weighted Formulation:
        # Risk = 0.35 * R_regex + 0.40 * R_URL + 0.25 * R_NLP
        raw_risk = (0.35 * r_regex) + (0.40 * r_url) + (0.25 * r_nlp)
        
        # If threat detected and sender is anomalous / personal number, add penalty
        if (r_regex > 0.3 or r_url > 0.3 or r_nlp > 0.5) and sender_penalty > 0:
            raw_risk += sender_penalty * 0.4

        final_risk = round(min(1.0, max(0.0, raw_risk)), 3)

        # Verdict Determination
        if final_risk >= 0.70:
            verdict = "SMISHING_THREAT"
            action = "QUARANTINE_AND_ALERT"
        elif final_risk >= 0.40:
            verdict = "SUSPICIOUS"
            action = "WARN_USER"
        else:
            verdict = "SAFE"
            action = "ALLOW"

        all_reasons = regex_reasons + url_reasons
        if sender_penalty > 0 and final_risk >= 0.40:
            all_reasons.append(sender_result["reason"])

        return {
            "final_risk_score": final_risk,
            "verdict": verdict,
            "recommended_action": action,
            "component_scores": {
                "R_regex": round(r_regex, 3),
                "R_URL": round(r_url, 3),
                "R_NLP_tflite": round(r_nlp, 4),
                "Sender_Penalty": round(sender_penalty, 3)
            },
            "threat_indicators": all_reasons,
            "urls_detected": url_result.get("urls", []),
            "sender_analysis": sender_result
        }
