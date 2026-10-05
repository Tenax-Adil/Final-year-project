import json
from expense_parser import IndianExpenseParser

test_sms_list = [
    ("VK-HDFCBK", "Your A/c 5678 is debited for Rs.450.00 on 29-Sep-26 towards Swiggy via UPI ref 429381928371. Avl Bal: Rs.14,250.50 - HDFC Bank"),
    ("AD-SBIINB", "Rs 2,890.00 debited from A/c XX1234 on 28/09/26 at HPCL Petrol Pump. Bal: Rs 45,120.00. If not done by you, call 18002586161."),
    ("VM-ICICIB", "Paid Rs.1,299.00 to Blinkit using UPI ID user@icici. UPI Ref No: 991823719283. Updated Balance in A/c 9012 is Rs.8,400.00."),
    ("VK-KOTAKB", "Alert: Rs.3,499.00 spent on your Kotak Mahindra Bank Credit Card ending 4411 at Amazon India on 29-SEP-2026. Available limit: Rs.82,000.00."),
    ("AD-PNBSMS", "Your A/c 3321 is credited with Rs.65,000.00 on 29-Sep-26 by NEFT/Salary from INFOSYS LTD. Total Bal: Rs.95,400.00 - Punjab National Bank"),
    ("JM-HDFCBK", "839201 is your secret OTP for transaction of INR 450.00 at Swiggy. Valid for 5 mins. NEVER share OTP with anyone."),
]

parser = IndianExpenseParser()
print("=" * 70)
print("INDIAN BANKING DETERMINISTIC REGEX PARSER TEST")
print("=" * 70)

for sender, sms in test_sms_list:
    res = parser.parse(sms, sender)
    print(f"\n[SENDER]: {sender}")
    print(f"[SMS]:    {sms}")
    if res:
        print(f"[PARSED]: Type={res['type']} | Amt=Rs.{res['amount']:,.2f} | Bank={res['bank']} | Merchant={res['merchant']} | Cat={res['category']} | Latency={res['parsing_latency_ms']}ms")
    else:
        print("[PARSED]: Non-financial / OTP message ignored for expense tracking.")

print("\n" + "=" * 70)
print("ALL PARSER TESTS COMPLETED SUCCESSFULLY!")
print("=" * 70)
