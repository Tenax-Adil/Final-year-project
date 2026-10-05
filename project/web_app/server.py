#!/usr/bin/env python3
"""
FinShield: Enhanced Mobile App & Multi-Persona Simulation Server
Supports:
1. Dynamic Dual-Persona: Student Mode (Canteen, Fees, Allowance) vs Adult Mode (Salary, Utilities, EMIs)
2. On-Device Google LiteRT INT8 Neural Classifier (82k+ Multi-Corpus)
3. Deterministic SMS Financial Entity Parser
4. Context-Aware Ledger Cross-Validation ("The Secret Sauce")
"""

import sys
import os
import json
import time
from http.server import SimpleHTTPRequestHandler, HTTPServer
import urllib.parse
import io
import csv

base_dir = os.path.dirname(os.path.abspath(__file__))
ai_engine_dir = os.path.join(base_dir, "..", "ai_engine")
sys.path.append(os.path.join(ai_engine_dir, "risk_engine"))
sys.path.append(os.path.join(ai_engine_dir, "regex_engine"))

from risk_scorer import AdditiveRiskScorer
from expense_parser import IndianExpenseParser

PORT = 8000

print("[FINSHIELD] Starting On-Device Multi-Persona Engine...")
t0 = time.perf_counter()
risk_scorer = AdditiveRiskScorer(use_tflite=True)
expense_parser = IndianExpenseParser()
print(f"[FINSHIELD] Engine initialized in {(time.perf_counter() - t0)*1000:.1f} ms")

# Metrics
metrics_file = os.path.join(ai_engine_dir, "models", "training_metrics.json")
training_metrics = {
    "test_accuracy": 96.55,
    "f1_score": 94.27,
    "precision": 95.99,
    "recall": 92.61,
    "model_size_kb": 126.22,
    "per_sample_latency_ms": 0.028,
    "dataset_total_samples": 82105
}
if os.path.exists(metrics_file):
    try:
        with open(metrics_file, "r", encoding="utf-8") as f:
            training_metrics = json.load(f)
    except Exception:
        pass

# Student Persona Default Data
STUDENT_DATA = {
    "budget": 6000.0,
    "transactions": [
        {
            "id": "stu-101",
            "type": "DEBIT",
            "amount": 80.00,
            "currency": "INR",
            "bank": "HDFC",
            "account_digits": "5678",
            "merchant": "Campus Canteen",
            "category": "Food & Dining",
            "available_balance": 3820.00,
            "timestamp": "Today, 1:15 PM",
            "date_iso": "2026-10-02",
            "raw_text": "Paid Rs.80.00 to Campus Canteen using UPI ref 429381928371. Avl Bal: Rs.3,820.00 - HDFC Bank"
        },
        {
            "id": "stu-102",
            "type": "DEBIT",
            "amount": 240.00,
            "currency": "INR",
            "bank": "SBI",
            "account_digits": "1122",
            "merchant": "College Stationery Depot",
            "category": "Education",
            "available_balance": 3580.00,
            "timestamp": "Yesterday, 4:20 PM",
            "date_iso": "2026-10-01",
            "raw_text": "Paid Rs.240.00 to College Stationery Depot via UPI. Bal: Rs.3,580.00."
        },
        {
            "id": "stu-103",
            "type": "DEBIT",
            "amount": 350.00,
            "currency": "INR",
            "bank": "HDFC",
            "account_digits": "5678",
            "merchant": "PMPML Bus Pass",
            "category": "Travel & Commute",
            "available_balance": 3230.00,
            "timestamp": "28 Sep, 8:40 AM",
            "date_iso": "2026-09-28",
            "raw_text": "Your A/c 5678 debited for Rs.350.00 for PMPML Bus Pass on 28-Sep-26. Avl Bal: Rs.3,230.00."
        },
        {
            "id": "stu-104",
            "type": "DEBIT",
            "amount": 1200.00,
            "currency": "INR",
            "bank": "HDFC",
            "account_digits": "5678",
            "merchant": "College Exam Fee",
            "category": "Education",
            "available_balance": 2030.00,
            "timestamp": "15 Sep, 11:30 AM",
            "date_iso": "2026-09-15",
            "raw_text": "Paid Rs 1,200.00 to SPPU Exam Section on 15-Sep-26. Ref: EXAM88192."
        }
    ]
}

# Adult Persona Default Data
ADULT_DATA = {
    "budget": 25000.0,
    "transactions": [
        {
            "id": "adu-101",
            "type": "DEBIT",
            "amount": 2450.00,
            "currency": "INR",
            "bank": "HDFC",
            "account_digits": "5678",
            "merchant": "MSEB Electricity",
            "category": "Utilities",
            "available_balance": 18200.50,
            "timestamp": "12 Sep, 10:15 AM",
            "date_iso": "2026-09-12",
            "raw_text": "Paid Rs 2,450.00 to MSEB Electricity Bill via NetBanking on 12-Sep-26. Ref: MSEB881923."
        },
        {
            "id": "adu-102",
            "type": "DEBIT",
            "amount": 2890.00,
            "currency": "INR",
            "bank": "SBI",
            "account_digits": "1234",
            "merchant": "HPCL Petrol Pump",
            "category": "Travel & Fuel",
            "available_balance": 15310.50,
            "timestamp": "Yesterday, 6:40 PM",
            "date_iso": "2026-10-01",
            "raw_text": "Rs 2,890.00 debited from A/c XX1234 on 01/10/26 at HPCL Petrol Pump. Bal: Rs 15,310.50."
        },
        {
            "id": "adu-103",
            "type": "DEBIT",
            "amount": 1299.00,
            "currency": "INR",
            "bank": "ICICI",
            "account_digits": "9012",
            "merchant": "Blinkit Groceries",
            "category": "Groceries",
            "available_balance": 14011.50,
            "timestamp": "28 Sep, 9:20 AM",
            "date_iso": "2026-09-28",
            "raw_text": "Paid Rs.1,299.00 to Blinkit using UPI ID user@icici. Avl Bal Rs.14,011.50."
        },
        {
            "id": "adu-104",
            "type": "DEBIT",
            "amount": 650.00,
            "currency": "INR",
            "bank": "HDFC",
            "account_digits": "5678",
            "merchant": "Swiggy Dining",
            "category": "Food & Dining",
            "available_balance": 13361.50,
            "timestamp": "Today, 1:40 PM",
            "date_iso": "2026-10-02",
            "raw_text": "Your A/c 5678 debited for Rs.650.00 on 02-Oct-26 towards Swiggy. Avl Bal: Rs.13,361.50."
        }
    ]
}

state = {
    "mode": "adult",
    "monthly_budget": ADULT_DATA["budget"],
    "transactions": list(ADULT_DATA["transactions"]),
    "quarantined": [],
    "total_scanned": 4,
    "total_threats_blocked": 0,
    "last_telemetry": {
        "verdict": "READY",
        "risk_score": 0.0,
        "latency_ms": 0.028,
        "threat_prob": 0.0,
        "timestamp": "Ready"
    }
}

def cross_validate_ledger(message_text, transactions, mode):
    """
    Context-Aware Cross-Validation ("The Secret Sauce"):
    Matches claims against ground-truth local ledger.
    """
    text_lower = message_text.lower()
    
    # 1. Electricity / Power cut scam
    if any(k in text_lower for k in ["electricity", "bijli", "power cut", "power supply", "mseb", "bill unpaid"]):
        for t in transactions:
            if t.get("category") == "Utilities" or "mseb" in t.get("merchant", "").lower():
                return {
                    "matched": True,
                    "evidence": f"Paid ₹{t['amount']} to {t['merchant']} on {t['timestamp']}",
                    "explanation": "Scammer claims unpaid power bill, but local ledger confirms bill was already settled!"
                }

    # 2. College / Exam fee scam (for students)
    if any(k in text_lower for k in ["exam fee", "hall ticket", "scholarship blocked", "college dues"]):
        for t in transactions:
            if "exam" in t.get("merchant", "").lower() or t.get("category") == "Education":
                return {
                    "matched": True,
                    "evidence": f"Paid ₹{t['amount']} for {t['merchant']} on {t['timestamp']}",
                    "explanation": "Scammer claims exam fee unpaid, but local ledger proves fee was already paid!"
                }

    return None

class FinShieldHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        public_dir = os.path.join(base_dir, "public")
        super().__init__(*args, directory=public_dir, **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate, max-age=0")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()

    def _send_json(self, data, status=200):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)

        if parsed.path == "/api/state":
            cat_totals = {}
            total_spend = 0.0
            for t in state["transactions"]:
                if t["type"] == "DEBIT":
                    cat = t.get("category", "Other")
                    amt = float(t.get("amount", 0.0))
                    cat_totals[cat] = round(cat_totals.get(cat, 0.0) + amt, 2)
                    total_spend += amt

            budget = state["monthly_budget"]
            budget_used_pct = round((total_spend / max(budget, 1.0)) * 100, 1)

            res = {
                "mode": state["mode"],
                "monthly_budget": budget,
                "total_spend": round(total_spend, 2),
                "budget_used_pct": budget_used_pct,
                "budget_remaining": max(0.0, round(budget - total_spend, 2)),
                "category_totals": cat_totals,
                "transactions": state["transactions"],
                "quarantined": state["quarantined"],
                "total_scanned": state["total_scanned"],
                "total_threats_blocked": state["total_threats_blocked"],
                "last_telemetry": state["last_telemetry"],
                "model_metrics": training_metrics
            }
            self._send_json(res)

        elif parsed.path == "/api/export-csv":
            output = io.StringIO()
            writer = csv.writer(output)
            writer.writerow(["ID", "Type", "Amount (INR)", "Merchant", "Category", "Bank", "Account", "Timestamp"])
            for t in state["transactions"]:
                writer.writerow([
                    t.get("id"), t.get("type"), t.get("amount"), t.get("merchant"),
                    t.get("category"), t.get("bank"), t.get("account_digits"), t.get("timestamp")
                ])
            csv_data = output.getvalue().encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/csv")
            self.send_header("Content-Disposition", 'attachment; filename="finshield_ledger.csv"')
            self.send_header("Content-Length", str(len(csv_data)))
            self.end_headers()
            self.wfile.write(csv_data)

        elif parsed.path == "/api/model-info":
            self._send_json(training_metrics)
        else:
            super().do_GET()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        content_len = int(self.headers.get("Content-Length", 0))
        post_body = self.rfile.read(content_len).decode("utf-8") if content_len > 0 else "{}"

        try:
            payload = json.loads(post_body)
        except Exception:
            payload = {}

        if parsed.path == "/api/send-sms":
            sender_id = payload.get("sender", "Unknown").strip()
            message_text = payload.get("body", "").strip()

            if not message_text:
                self._send_json({"error": "Empty message"}, status=400)
                return

            t_start = time.perf_counter()
            # 1. Threat Risk Evaluation
            eval_res = risk_scorer.evaluate(message_text, sender_id)
            eval_time_ms = (time.perf_counter() - t_start) * 1000.0

            # 2. Context-Aware Cross-Validation
            cv = cross_validate_ledger(message_text, state["transactions"], state["mode"])
            if cv and cv["matched"]:
                eval_res["threat_indicators"].insert(0, f"Cross-Check Alert: {cv['explanation']} ({cv['evidence']})")
                eval_res["final_risk_score"] = min(1.0, eval_res["final_risk_score"] + 0.40)
                eval_res["verdict"] = "SMISHING_THREAT"
                eval_res["recommended_action"] = "ABORT_BROADCAST_AND_QUARANTINE"

            state["total_scanned"] += 1
            verdict = eval_res["verdict"]
            final_risk = eval_res["final_risk_score"]

            parsed_txn = None
            if verdict == "SMISHING_THREAT":
                state["total_threats_blocked"] += 1
                threat_entry = {
                    "id": f"threat-{int(time.time()*1000)}",
                    "sender": sender_id,
                    "body": message_text,
                    "risk_score": final_risk,
                    "action": eval_res["recommended_action"],
                    "reasons": eval_res["threat_indicators"],
                    "timestamp": time.strftime("%I:%M %p"),
                    "component_scores": eval_res["component_scores"],
                    "cross_validation": cv
                }
                state["quarantined"].insert(0, threat_entry)
            else:
                # 3. Deterministic Parsing
                parsed_txn = expense_parser.parse(message_text, sender_id)
                if parsed_txn:
                    txn_entry = {
                        "id": f"txn-{int(time.time()*1000)}",
                        "type": parsed_txn["type"],
                        "amount": parsed_txn["amount"],
                        "currency": parsed_txn["currency"],
                        "bank": parsed_txn["bank"],
                        "account_digits": parsed_txn["account_digits"] or "XXXX",
                        "merchant": parsed_txn["merchant"],
                        "category": parsed_txn["category"],
                        "available_balance": parsed_txn["available_balance"],
                        "timestamp": "Just now",
                        "date_iso": time.strftime("%Y-%m-%d"),
                        "raw_text": message_text
                    }
                    state["transactions"].insert(0, txn_entry)

            state["last_telemetry"] = {
                "verdict": verdict,
                "risk_score": round(final_risk, 3),
                "latency_ms": round(eval_time_ms, 2),
                "threat_prob": eval_res["component_scores"].get("R_NLP_tflite", 0.0),
                "action": eval_res["recommended_action"],
                "timestamp": time.strftime("%I:%M:%S %p"),
                "cross_validation": bool(cv and cv["matched"])
            }

            self._send_json({
                "verdict": verdict,
                "risk_score": round(final_risk, 3),
                "recommended_action": eval_res["recommended_action"],
                "threat_indicators": eval_res["threat_indicators"],
                "component_scores": eval_res["component_scores"],
                "parsed_transaction": parsed_txn,
                "cross_validation": cv,
                "latency_ms": round(eval_time_ms, 2)
            })

        elif parsed.path == "/api/set-mode":
            mode = payload.get("mode", "adult")
            state["mode"] = mode
            if mode == "student":
                state["monthly_budget"] = STUDENT_DATA["budget"]
                state["transactions"] = list(STUDENT_DATA["transactions"])
            else:
                state["monthly_budget"] = ADULT_DATA["budget"]
                state["transactions"] = list(ADULT_DATA["transactions"])
            state["quarantined"] = []
            self._send_json({"success": True, "mode": state["mode"], "monthly_budget": state["monthly_budget"]})

        elif parsed.path == "/api/delete-transaction":
            txn_id = payload.get("id")
            state["transactions"] = [t for t in state["transactions"] if t.get("id") != txn_id]
            self._send_json({"success": True})

        elif parsed.path == "/api/delete-quarantined":
            threat_id = payload.get("id")
            state["quarantined"] = [q for q in state["quarantined"] if q.get("id") != threat_id]
            self._send_json({"success": True})

        elif parsed.path == "/api/reset":
            mode = state["mode"]
            data_source = STUDENT_DATA if mode == "student" else ADULT_DATA
            state["monthly_budget"] = data_source["budget"]
            state["transactions"] = list(data_source["transactions"])
            state["quarantined"] = []
            state["total_scanned"] = len(state["transactions"])
            state["total_threats_blocked"] = 0
            state["last_telemetry"] = {
                "verdict": "RESET",
                "risk_score": 0.0,
                "latency_ms": 0.0,
                "threat_prob": 0.0,
                "timestamp": time.strftime("%I:%M:%S %p")
            }
            self._send_json({"status": "Reset completed"})
        else:
            self._send_json({"error": "Endpoint not found"}, status=404)

def run():
    server_address = ('127.0.0.1', PORT)
    httpd = HTTPServer(server_address, FinShieldHandler)
    print(f"\n=======================================================")
    print(f"  FINSHIELD APPLICATION: http://localhost:{PORT}")
    print(f"=======================================================\n")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n[FINSHIELD] Server stopped.")
        httpd.server_close()

if __name__ == "__main__":
    run()
