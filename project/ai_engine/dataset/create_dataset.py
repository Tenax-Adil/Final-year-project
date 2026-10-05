"""
Indian Financial & Smishing SMS Dataset Generator
Generates a representative, labeled dataset of Indian SMS messages:
- Category 0: Legitimate Bank Debit & Transactional SMS
- Category 1: Legitimate Bank Credit & Salary/Refund SMS
- Category 2: Legitimate 2FA OTP & Service SMS
- Category 3: Smishing / Phishing / Fraud Threat Alerts
"""

import csv
import random
import os

BANKS = [
    ("HDFCBK", "HDFC Bank"),
    ("SBIINB", "State Bank of India"),
    ("ICICIB", "ICICI Bank"),
    ("AXISBK", "Axis Bank"),
    ("KOTAKB", "Kotak Mahindra Bank"),
    ("PNBSMS", "Punjab National Bank"),
    ("BOBSMS", "Bank of Baroda"),
    ("PAYTMB", "Paytm Payments Bank"),
]

MERCHANTS = [
    ("Swiggy", "Food & Dining"),
    ("Zomato", "Food & Dining"),
    ("Blinkit", "Groceries"),
    ("Zepto", "Groceries"),
    ("Amazon India", "Shopping"),
    ("Flipkart", "Shopping"),
    ("Myntra", "Shopping"),
    ("Uber India", "Travel & Fuel"),
    ("Ola Cabs", "Travel & Fuel"),
    ("HPCL Petrol", "Travel & Fuel"),
    ("BPCL Pump", "Travel & Fuel"),
    ("MSEB Electricity", "Utilities"),
    ("Tata Power", "Utilities"),
    ("Airtel Prepaid", "Utilities"),
    ("Jio Infocomm", "Utilities"),
    ("Zerodha", "Investment"),
    ("Groww", "Investment"),
]

SMISHING_TEMPLATES = [
    ("Dear SBI Customer, your YONO account has been suspended due to pending KYC. Click {url} to update your PAN immediately to avoid permanent deactivation.", "URGENT_KYC_SUSPENSION"),
    ("Urgent Alert: Your electricity power supply will be disconnected tonight at 9:30 PM due to unpaid previous month bill. Contact electricity officer immediately at {phone} or pay via {url}", "ELECTRICITY_DISCONNECTION"),
    ("Congratulations! You have won a cash reward of Rs {amount} in the lucky lottery draw. Claim your prize instantly in your bank account: {url}", "LOTTERY_CASH_PRIZE"),
    ("Dear HDFC User, your credit card reward points worth Rs {amount} are expiring today. Redeem cash directly into your bank account here: {url}", "REWARD_POINTS_EXPIRE"),
    ("Security Alert: Unauthorized login attempt detected on your bank account from IP 142.250.190.46. If this was not you, block your account now at {url}", "FAKE_SECURITY_ALERT"),
    ("Speed Post: Your consignment parcel delivery failed due to incorrect address information. Update your delivery address within 24 hours at {url} to avoid return to sender.", "SPEED_POST_DELIVERY"),
    ("Income Tax Notice: Refund of Rs {amount} has been approved for your PAN card. Verify your bank account details at {url} to receive immediate direct credit.", "INCOME_TAX_REFUND"),
    ("Dear Customer, your SIM card will be deactivated within 12 hours as per TRAI mandate. Complete 4G/5G digital e-KYC verification here: {url}", "SIM_DEACTIVATION"),
    ("Payment Failed: Rs {amount} debited from your account towards order #8921. For instant 100% refund, install our customer support app: {url}", "FAKE_REFUND_APK"),
    ("Bank Alert: A pre-approved instant personal loan of Rs 5,00,000 at 0% interest is waiting for you. Disburse to bank without documents: {url}", "PRE_APPROVED_LOAN_TRAP"),
]

SUSPICIOUS_DOMAINS = [
    "http://sbi-yono-update.top/login.php",
    "http://hdfc-reward-claim.xyz/points",
    "http://icici-pan-verify.club/auth",
    "http://192.168.1.105:8080/bank-support.apk",
    "https://bit.ly/sbi-pan-kyc-now",
    "https://tinyurl.com/electricity-bill-pay-mseb",
    "http://speedpost-tracking-india.click/update",
    "http://incometax-refund-gov.work/verify",
    "http://sim-5g-upgrade.live/kyc",
    "http://airtel-5g-activation.vip/offer",
]

def generate_records():
    records = []
    
    # 1. Generate Legitimate Debits (400 records)
    for i in range(400):
        sender_code, bank_name = random.choice(BANKS)
        sender_header = f"VK-{sender_code}"
        merchant, category = random.choice(MERCHANTS)
        amount = round(random.uniform(50.0, 15000.0), 2)
        acc_digits = f"{random.randint(1000, 9999)}"
        balance = round(random.uniform(2000.0, 150000.0), 2)
        ref_no = f"{random.randint(100000000000, 999999999999)}"
        
        template_choice = i % 4
        if template_choice == 0:
            text = f"Your A/c {acc_digits} is debited for Rs.{amount:,.2f} on {random.randint(1,28):02d}-Sep-26 towards {merchant} via UPI ref {ref_no}. Avl Bal: Rs.{balance:,.2f} - {bank_name}"
        elif template_choice == 1:
            text = f"Rs {amount:,.2f} debited from A/c XX{acc_digits} on {random.randint(1,28):02d}/09/26 at {merchant}. Bal: Rs {balance:,.2f}. If not done by you, call 18002586161."
        elif template_choice == 2:
            text = f"Alert: Rs.{amount:,.2f} spent on your {bank_name} Credit Card ending {acc_digits} at {merchant} on {random.randint(1,28):02d}-SEP-2026. Available limit: Rs.{balance:,.2f}."
        else:
            text = f"Paid Rs.{amount:,.2f} to {merchant} using UPI ID user@{sender_code.lower()}. UPI Ref No: {ref_no}. Updated Balance in A/c {acc_digits} is Rs.{balance:,.2f}."
            
        records.append({
            "sender_id": sender_header,
            "message_text": text,
            "label": "HAM",
            "is_smishing": 0,
            "type": "DEBIT",
            "category": category,
            "amount": amount
        })

    # 2. Generate Legitimate Credits & Salary (200 records)
    for i in range(200):
        sender_code, bank_name = random.choice(BANKS)
        sender_header = f"AD-{sender_code}"
        amount = round(random.uniform(500.0, 95000.0), 2)
        acc_digits = f"{random.randint(1000, 9999)}"
        balance = round(random.uniform(5000.0, 250000.0), 2)
        ref_no = f"{random.randint(100000000000, 999999999999)}"
        
        if i % 2 == 0:
            text = f"Your A/c {acc_digits} is credited with Rs.{amount:,.2f} on {random.randint(1,28):02d}-Sep-26 by NEFT/Salary from INFOSYS LTD. Total Bal: Rs.{balance:,.2f} - {bank_name}"
            cat = "Salary"
        else:
            text = f"Rs.{amount:,.2f} credited to {bank_name} A/c ending {acc_digits} via UPI from Rahul Sharma (Ref: {ref_no}). Avl Bal: Rs.{balance:,.2f}."
            cat = "Transfer"
            
        records.append({
            "sender_id": sender_header,
            "message_text": text,
            "label": "HAM",
            "is_smishing": 0,
            "type": "CREDIT",
            "category": cat,
            "amount": amount
        })

    # 3. Generate Legitimate OTP & Service Notifications (200 records)
    for i in range(200):
        sender_code, bank_name = random.choice(BANKS)
        sender_header = f"JM-{sender_code}"
        otp = f"{random.randint(100000, 999999)}"
        amount = round(random.uniform(100.0, 8000.0), 2)
        
        if i % 2 == 0:
            text = f"{otp} is your secret OTP for transaction of INR {amount:,.2f} at Swiggy. Valid for 5 mins. NEVER share OTP with anyone, bank staff never calls asking for OTP."
        else:
            text = f"OTP for NetBanking login is {otp}. Do NOT disclose to anyone. If not requested by you, immediately report at {bank_name} helpline."
            
        records.append({
            "sender_id": sender_header,
            "message_text": text,
            "label": "HAM",
            "is_smishing": 0,
            "type": "OTP",
            "category": "Security",
            "amount": amount
        })

    # 4. Generate Realistic Smishing Attack Alerts (400 records)
    for i in range(400):
        template, attack_type = random.choice(SMISHING_TEMPLATES)
        url = random.choice(SUSPICIOUS_DOMAINS)
        amount = random.choice([2500, 4850, 9999, 25000, 50000])
        phone = f"+91 {random.randint(7000000000, 9999999999)}"
        
        # Spoofed or suspicious sender header (often random 10-digit number or fake brand header)
        if random.random() < 0.6:
            sender = f"+91{random.randint(7000000000, 9999999999)}"
        else:
            sender = random.choice(["VM-SBIPAN", "VK-YONOKY", "BP-MSEBPY", "DZ-POSTIN", "TX-REWARD"])
            
        text = template.format(url=url, amount=amount, phone=phone)
        records.append({
            "sender_id": sender,
            "message_text": text,
            "label": "SMISHING",
            "is_smishing": 1,
            "type": "THREAT",
            "category": attack_type,
            "amount": amount
        })

    return records

def main():
    records = generate_records()
    random.shuffle(records)
    out_path = os.path.join(os.path.dirname(__file__), "indian_sms_dataset.csv")
    
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["sender_id", "message_text", "label", "is_smishing", "type", "category", "amount"])
        writer.writeheader()
        writer.writerows(records)
        
    print(f"Generated {len(records)} realistic Indian SMS samples saved to: {out_path}")
    ham_count = sum(1 for r in records if r["is_smishing"] == 0)
    spam_count = sum(1 for r in records if r["is_smishing"] == 1)
    print(f"Distribution: {ham_count} Legitimate (HAM) / {spam_count} Smishing Threats")

if __name__ == "__main__":
    main()
