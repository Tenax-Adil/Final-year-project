from risk_scorer import AdditiveRiskScorer

test_cases = [
    # 1. Genuine Bank Debit
    ("VK-HDFCBK", "Your A/c 5678 is debited for Rs.450.00 on 29-Sep-26 towards Swiggy via UPI ref 429381928371. Avl Bal: Rs.14,250.50 - HDFC Bank"),
    # 2. Genuine Salary Credit
    ("AD-SBIINB", "Your A/c 3321 is credited with Rs.65,000.00 on 29-Sep-26 by NEFT/Salary from INFOSYS LTD. Total Bal: Rs.95,400.00 - State Bank of India"),
    # 3. Smishing: YONO KYC Suspension Trap
    ("+919876543210", "Dear SBI Customer, your YONO account has been suspended due to pending KYC. Click http://sbi-yono-update.top/login.php to update your PAN immediately to avoid permanent deactivation."),
    # 4. Smishing: Electricity Disconnection Trap
    ("+918877665544", "Urgent Alert: Your electricity power supply will be disconnected tonight at 9:30 PM due to unpaid previous month bill. Pay immediately via http://tinyurl.com/electricity-bill-pay-mseb"),
    # 5. Smishing: Direct APK Dropper
    ("VM-SBIPAN", "Payment Failed: Rs 4850 debited towards order #8921. For instant 100% refund, install our customer support app: http://192.168.1.105:8080/bank-support.apk"),
    # 6. Smishing: Fake Lottery Cash Prize
    ("+917711223344", "Congratulations! You have won a cash reward of Rs 25,000 in the lucky lottery draw. Claim your prize instantly in your bank account: http://hdfc-reward-claim.xyz/points"),
]

scorer = AdditiveRiskScorer(use_tflite=True)

print("=" * 80)
print("ADDITIVE SMISHING RISK ENGINE + TFLITE NEURAL INFERENCE TEST")
print("=" * 80)

for sender, sms in test_cases:
    res = scorer.evaluate(sms, sender)
    print(f"\n[SENDER]:  {sender}")
    print(f"[SMS]:     {sms}")
    print(f"[VERDICT]: {res['verdict']} (Final Score: {res['final_risk_score']}) -> Action: {res['recommended_action']}")
    print(f"[SCORES]:  R_regex={res['component_scores']['R_regex']} | R_URL={res['component_scores']['R_URL']} | TFLite_NLP={res['component_scores']['R_NLP_tflite']}")
    if res['threat_indicators']:
        print(f"[THREATS]: {', '.join(res['threat_indicators'])}")

print("\n" + "=" * 80)
print("ALL RISK ENGINE + TFLITE TESTS COMPLETED!")
print("=" * 80)
