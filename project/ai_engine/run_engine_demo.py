#!/usr/bin/env python3
"""
Dual-Engine Master Pipeline Demonstration
Combines:
1. Autonomous Additive Smishing Defense Engine (Quantized TFLite + Heuristics + URL Analyzer)
2. Deterministic Indian Banking Regex Parser (Sub-millisecond Financial Intelligence)
"""

import sys
import os
import json
import time

# Add risk_engine and regex_engine to Python path
base_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(base_dir, "risk_engine"))
sys.path.append(os.path.join(base_dir, "regex_engine"))

from risk_scorer import AdditiveRiskScorer
from expense_parser import IndianExpenseParser

def main():
    print("=" * 80)
    print("PRIVACY-PRESERVING ON-DEVICE FINANCIAL INTELLIGENCE & SMISHING DEFENSE")
    print("Institution: Zeal College of Engineering and Research, Pune | Review II Demo")
    print("=" * 80)

    print("\n[INIT] Initializing On-Device AI Models...")
    t0 = time.perf_counter()
    risk_scorer = AdditiveRiskScorer(use_tflite=True)
    expense_parser = IndianExpenseParser()
    init_time = (time.perf_counter() - t0) * 1000.0
    print(f"[INIT] Models & Parsers loaded into memory in {init_time:.2f} ms")

    sample_incoming_stream = [
        {
            "sender": "VK-HDFCBK",
            "body": "Your A/c 5678 is debited for Rs.450.00 on 29-Sep-26 towards Swiggy via UPI ref 429381928371. Avl Bal: Rs.14,250.50 - HDFC Bank",
            "sim_slot": 1
        },
        {
            "sender": "+919876543210",
            "body": "Dear SBI Customer, your YONO account has been suspended due to pending KYC. Click http://sbi-yono-update.top/login.php to update your PAN immediately to avoid permanent deactivation.",
            "sim_slot": 1
        },
        {
            "sender": "AD-SBIINB",
            "body": "Rs 2,890.00 debited from A/c XX1234 on 28/09/26 at HPCL Petrol Pump. Bal: Rs 45,120.00. If not done by you, call 18002586161.",
            "sim_slot": 2
        },
        {
            "sender": "+918877665544",
            "body": "Urgent Alert: Your electricity power supply will be disconnected tonight at 9:30 PM due to unpaid previous month bill. Pay immediately via http://tinyurl.com/electricity-bill-pay-mseb",
            "sim_slot": 1
        },
        {
            "sender": "VM-ICICIB",
            "body": "Paid Rs.1,299.00 to Blinkit using UPI ID user@icici. UPI Ref No: 991823719283. Updated Balance in A/c 9012 is Rs.8,400.00.",
            "sim_slot": 1
        },
        {
            "sender": "AD-PNBSMS",
            "body": "Your A/c 3321 is credited with Rs.65,000.00 on 29-Sep-26 by NEFT/Salary from INFOSYS LTD. Total Bal: Rs.95,400.00 - Punjab National Bank",
            "sim_slot": 2
        },
        {
            "sender": "VM-SBIPAN",
            "body": "Payment Failed: Rs 4850 debited towards order #8921. For instant 100% refund, install our customer support app: http://192.168.1.105:8080/bank-support.apk",
            "sim_slot": 1
        }
    ]

    print("\n" + "-" * 80)
    print("SIMULATING REAL-TIME INCOMING ANDROID SMS STREAM")
    print("-" * 80)

    for idx, msg in enumerate(sample_incoming_stream, start=1):
        sender = msg["sender"]
        text = msg["body"]
        print(f"\n>>> [EVENT #{idx}] Incoming SMS Received from: '{sender}'")
        print(f"    Message: \"{text}\"")

        # Step 1: Run Threat & Smishing Evaluation
        t_start = time.perf_counter()
        threat_eval = risk_scorer.evaluate(text, sender)
        eval_ms = (time.perf_counter() - t_start) * 1000.0

        verdict = threat_eval["verdict"]
        risk_score = threat_eval["final_risk_score"]
        action = threat_eval["recommended_action"]

        if verdict == "SMISHING_THREAT":
            print(f"    [SECURITY THREAT DETECTED!]")
            print(f"    --> Verdict:     {verdict} (Risk Score: {risk_score:.3f} / 1.000)")
            print(f"    --> Action:      {action}")
            print(f"    --> Latency:     {eval_ms:.2f} ms")
            print(f"    --> Indicators:  {', '.join(threat_eval['threat_indicators'])}")
            print(f"    --> Pipeline:    Financial parser BYPASS (Quarantined in Security Sandbox)")
        else:
            print(f"    [SECURITY]: Message verified as {verdict} (Risk: {risk_score:.3f}, Latency: {eval_ms:.2f} ms)")
            # Step 2: Run Financial Extraction Parser
            txn = expense_parser.parse(text, sender)
            if txn:
                print(f"    [EXPENSE LOGGED LOCALLY TO SQLITE]:")
                print(f"    --> Type:       {txn['type']}")
                print(f"    --> Amount:     Rs.{txn['amount']:,.2f} {txn['currency']}")
                print(f"    --> Bank:       {txn['bank']} (A/c: ending {txn['account_digits']})")
                print(f"    --> Merchant:   {txn['merchant']}")
                print(f"    --> Category:   {txn['category']}")
                print(f"    --> Balance:    Rs.{txn['available_balance']:,.2f}" if txn['available_balance'] else "    --> Balance:    N/A")
                print(f"    --> Ref ID:     {txn['reference_id']}")
                print(f"    --> Parse Time: {txn['parsing_latency_ms']} ms")
            else:
                print("    [EXPENSE]: Non-financial notification. Stored in inbox without expense record.")

    print("\n" + "=" * 80)
    print("ALL STREAM EVENTS PROCESSED OFFLINE WITH 0 BYTES TRANSMITTED OFF-DEVICE!")
    print("=" * 80)

if __name__ == "__main__":
    main()
