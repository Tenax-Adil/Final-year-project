"""
High-Diversity 1-Lakh (100,000) Indian SMS Dataset Generator
Includes:
- Legitimate Debits (UPI, Card, POS, ATM, NetBanking) across 20+ Banks
- Legitimate Credits (Salary, UPI, NEFT, Refunds)
- Legitimate Promos with Links (Hard Negatives: Zomato, Swiggy, Amazon, Myntra)
- Pure OTPs & Security Alerts
- Smishing Threats: Banking KYC, Electricity Scams, Speed Post, Income Tax,
  Lottery, Fake Loans, Work-From-Home Scams, APK Droppers
- Evasion Attacks (Samsung Research 2024: Y0N0, S-B-I, P@N)
- Hinglish Threats (Romanized Hindi)
"""

import csv
import random
import os
import time

BANKS = [
    ("HDFCBK", "HDFC Bank"),
    ("SBIINB", "State Bank of India"),
    ("ICICIB", "ICICI Bank"),
    ("AXISBK", "Axis Bank"),
    ("KOTAKB", "Kotak Mahindra Bank"),
    ("PNBSMS", "Punjab National Bank"),
    ("BOBSMS", "Bank of Baroda"),
    ("CANBNK", "Canara Bank"),
    ("UBISMS", "Union Bank of India"),
    ("INDBNK", "Indian Bank"),
    ("YESBNK", "Yes Bank"),
    ("IDFCSM", "IDFC FIRST Bank"),
    ("FEDBNK", "Federal Bank"),
    ("PAYTMB", "Paytm Payments Bank"),
    ("AIRTEL", "Airtel Payments Bank"),
    ("JUPITR", "Jupiter Money"),
    ("FIBANK", "Fi Money"),
    ("SARASW", "Saraswat Bank"),
    ("COSMOS", "Cosmos Bank"),
]

MERCHANTS = [
    ("Swiggy", "Food & Dining"),
    ("Zomato", "Food & Dining"),
    ("McDonald's", "Food & Dining"),
    ("Starbucks", "Food & Dining"),
    ("Blinkit", "Groceries"),
    ("Zepto", "Groceries"),
    ("BigBasket", "Groceries"),
    ("DMart Ready", "Groceries"),
    ("Amazon India", "Shopping"),
    ("Flipkart", "Shopping"),
    ("Myntra", "Shopping"),
    ("Ajio", "Shopping"),
    ("Nykaa", "Shopping"),
    ("Tata CLiQ", "Shopping"),
    ("Uber India", "Travel & Fuel"),
    ("Ola Cabs", "Travel & Fuel"),
    ("Rapido", "Travel & Fuel"),
    ("HPCL Petrol", "Travel & Fuel"),
    ("BPCL Petrol Pump", "Travel & Fuel"),
    ("Indian Oil Petrol", "Travel & Fuel"),
    ("IRCTC Official", "Travel & Fuel"),
    ("MakeMyTrip", "Travel & Fuel"),
    ("IndiGo Airlines", "Travel & Fuel"),
    ("MSEB Electricity", "Utilities"),
    ("Tata Power", "Utilities"),
    ("Adani Electricity", "Utilities"),
    ("Airtel Prepaid", "Utilities"),
    ("Jio Infocomm", "Utilities"),
    ("Vi Billdesk", "Utilities"),
    ("Zerodha Broking", "Investment"),
    ("Groww Invest", "Investment"),
    ("Angel One", "Investment"),
    ("Upstox", "Investment"),
]

PROMO_MERCHANTS = [
    ("Zomato", "zoma.to/order-now", "Craving biryani? Flat 50% OFF up to Rs 120 on your order. Use code HUNGRY."),
    ("Swiggy", "swiggy.com/offers", "Weekend Special: Get free delivery on orders above Rs 199 from top restaurants."),
    ("Myntra", "myntra.com/sale", "End of Season Sale is LIVE! Extra 20% off on premium footwear and apparel."),
    ("Amazon", "amzn.to/deals-india", "Great Indian Festival: Up to 40% discount on smartphones and electronics."),
    ("Flipkart", "fkrt.it/big-savings", "Big Billion Days sneak peek: Early access prices on fashion & gadgets."),
    ("Domino's", "dominos.co.in/menu", "Cheese Burst treat! Buy 1 Get 1 Free on all medium pizzas today only."),
]

SMISHING_ENGLISH = [
    ("Dear {bank_short} Customer, your account {acc} has been suspended due to pending KYC. Click {url} to update PAN immediately.", "KYC_SUSPENSION"),
    ("Urgent: Your electricity supply will be disconnected tonight at 9:30 PM due to unpaid bill of Rs {amount}. Pay immediately: {url}", "ELECTRICITY_CUT"),
    ("Congratulations! You won cash prize of Rs {amount} in lucky lottery draw. Claim directly into bank account: {url}", "LOTTERY_FRAUD"),
    ("Speed Post: Parcel consignment delivery failed due to incomplete house address. Update address within 24h at {url}", "SPEED_POST_FRAUD"),
    ("Income Tax Notice: Refund of Rs {amount} approved for your PAN card. Verify your bank account at {url} for instant credit.", "IT_REFUND"),
    ("Dear user, your SIM card will be blocked within 12 hours as per TRAI mandate. Complete 5G verification now: {url}", "SIM_BLOCK"),
    ("Failed Payment: Rs {amount} debited towards order. For instant full refund, install customer support app: {url}", "APK_DROPPER"),
    ("Pre-Approved Loan: Instant personal loan of Rs {loan_amount} approved at 0% interest. Disburse now without docs: {url}", "LOAN_TRAP"),
    ("Security Warning: Unauthorized transaction of Rs {amount} detected from IP 142.250.190.46. If not you, block account at {url}", "FAKE_SECURITY"),
    ("Dear Customer, your reward points worth Rs {amount} are expiring today. Redeem to bank balance immediately: {url}", "REWARDS_EXPIRY"),
    ("Work from home opportunity: Earn Rs 3,000 to 5,000 daily by liking YouTube videos and rating hotels. Join Telegram: {url}", "WFH_JOB_SCAM"),
]

SMISHING_HINGLISH = [
    ("Aapka {bank_short} khata suspend ho gaya hai. Turant PAN card update karein nahi toh account band ho jayega: {url}", "HINGLISH_KYC"),
    ("Bijli Vibhag Alert: Pichle mahine ka bill baki hone ke karan aaj raat 9:30 baje bijli kaat di jayegi. Turant bharein: {url}", "HINGLISH_ELECTRICITY"),
    ("Badhai ho! Aapne jeeta hai Rs {amount} ka inaam. Apne bank account mein lene ke liye yahan click karein: {url}", "HINGLISH_LOTTERY"),
    ("Aapka SIM card 24 ghante mein band ho jayega TRAI niyam anusaar. 5G e-KYC yahan complete karein: {url}", "HINGLISH_SIM"),
    ("Part time job: Ghar baithe kamayein Rs 2000-4000 daily YouTube channel subscribe karke. Click karein: {url}", "HINGLISH_JOB"),
]

EVASION_PATTERNS = [
    ("S-B-I Y-O-N-O", "sbi-yono"),
    ("Y0N0", "yono"),
    ("P@N c@rd", "pan card"),
    ("H.D.F.C", "hdfc"),
    ("B@nk Acc0unt", "bank account"),
    ("K-Y-C", "kyc"),
]

MALICIOUS_DOMAINS = [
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
    "http://bijli-mseb-portal.site/pay",
    "http://t.co/claim-refund-pan",
    "http://is.gd/axis-kyc-service",
    "http://cutt.ly/yono-unblock-fast",
    "http://103.224.182.245/apk/support.apk",
    "http://kotak-netbanking-verify.online/login",
    "http://pnb-yono-rewards.shop/cash",
]

def generate_100k(total_records=100000):
    records = []
    t0 = time.time()
    
    # 55% Legitimate Debits (55,000)
    num_debits = int(total_records * 0.50)
    # 15% Legitimate Credits (15,000)
    num_credits = int(total_records * 0.15)
    # 5% Pure OTPs (5,000)
    num_otps = int(total_records * 0.05)
    # 5% Legitimate Marketing Promos with links (Hard Negatives: 5,000)
    num_promos = int(total_records * 0.05)
    # 25% Smishing Threats (25,000) - English, Hinglish, Evasion
    num_smishing = total_records - (num_debits + num_credits + num_otps + num_promos)

    print(f"Generating {total_records} records...")
    print(f"  -> Debits:   {num_debits}")
    print(f"  -> Credits:  {num_credits}")
    print(f"  -> OTPs:     {num_otps}")
    print(f"  -> Promos:   {num_promos} (Hard Negatives with URLs)")
    print(f"  -> Smishing: {num_smishing} (Threats + Hinglish + Evasion)")

    # 1. Debits
    for i in range(num_debits):
        sender_code, bank_name = random.choice(BANKS)
        sender_header = f"{random.choice(['VK', 'AD', 'JM', 'VM', 'BZ', 'BW'])}-{sender_code}"
        merchant, category = random.choice(MERCHANTS)
        amount = round(random.uniform(20.0, 35000.0), 2)
        acc_digits = f"{random.randint(1000, 9999)}"
        balance = round(random.uniform(1500.0, 350000.0), 2)
        ref_no = f"{random.randint(100000000000, 999999999999)}"
        day = random.randint(1, 28)
        
        tpl = i % 5
        if tpl == 0:
            text = f"Your A/c {acc_digits} is debited for Rs.{amount:,.2f} on {day:02d}-Sep-26 towards {merchant} via UPI ref {ref_no}. Avl Bal: Rs.{balance:,.2f} - {bank_name}"
        elif tpl == 1:
            text = f"Rs {amount:,.2f} debited from A/c XX{acc_digits} on {day:02d}/09/26 at {merchant}. Bal: Rs {balance:,.2f}. If not done by you, call 18002586161."
        elif tpl == 2:
            text = f"Alert: Rs.{amount:,.2f} spent on your {bank_name} Credit Card ending {acc_digits} at {merchant} on {day:02d}-SEP-2026. Available limit: Rs.{balance:,.2f}."
        elif tpl == 3:
            text = f"Paid Rs.{amount:,.2f} to {merchant} using UPI ID user@{sender_code.lower()[:4]}. UPI Ref No: {ref_no}. Updated Balance in A/c {acc_digits} is Rs.{balance:,.2f}."
        else:
            text = f"Txn of INR {amount:,.2f} done on {bank_name} Card {acc_digits} at {merchant} on {day:02d}-Sep. Avl Bal INR {balance:,.2f}."

        records.append({
            "sender_id": sender_header,
            "message_text": text,
            "label": "HAM",
            "is_smishing": 0,
            "type": "DEBIT",
            "category": category,
            "amount": amount
        })

    # 2. Credits
    for i in range(num_credits):
        sender_code, bank_name = random.choice(BANKS)
        sender_header = f"{random.choice(['AD', 'VK', 'VM'])}-{sender_code}"
        amount = round(random.uniform(500.0, 150000.0), 2)
        acc_digits = f"{random.randint(1000, 9999)}"
        balance = round(random.uniform(5000.0, 500000.0), 2)
        ref_no = f"{random.randint(100000000000, 999999999999)}"
        day = random.randint(1, 28)
        
        if i % 3 == 0:
            text = f"Your A/c {acc_digits} is credited with Rs.{amount:,.2f} on {day:02d}-Sep-26 by NEFT/Salary from INFOSYS LTD. Total Bal: Rs.{balance:,.2f} - {bank_name}"
            cat = "Salary"
        elif i % 3 == 1:
            text = f"Rs.{amount:,.2f} credited to {bank_name} A/c ending {acc_digits} via UPI from Rahul Sharma (Ref: {ref_no}). Avl Bal: Rs.{balance:,.2f}."
            cat = "Transfer"
        else:
            text = f"Refund of Rs.{amount:,.2f} successfully credited to your {bank_name} A/c XX{acc_digits} for order #9821. Updated Bal: Rs.{balance:,.2f}."
            cat = "Refund"

        records.append({
            "sender_id": sender_header,
            "message_text": text,
            "label": "HAM",
            "is_smishing": 0,
            "type": "CREDIT",
            "category": cat,
            "amount": amount
        })

    # 3. OTPs
    for i in range(num_otps):
        sender_code, bank_name = random.choice(BANKS)
        sender_header = f"JM-{sender_code}"
        otp = f"{random.randint(100000, 999999)}"
        amount = round(random.uniform(100.0, 12000.0), 2)
        
        if i % 2 == 0:
            text = f"{otp} is your secret OTP for transaction of INR {amount:,.2f} at Swiggy. Valid for 5 mins. NEVER share OTP with anyone, bank staff never asks for OTP."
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

    # 4. Legitimate Marketing Promos with URLs (Hard Negatives)
    for i in range(num_promos):
        brand, link, body = random.choice(PROMO_MERCHANTS)
        sender = f"DM-{brand[:6].upper()}"
        text = f"{body} Visit https://{link} to claim your exclusive offer. T&C apply."
        records.append({
            "sender_id": sender,
            "message_text": text,
            "label": "HAM",
            "is_smishing": 0,
            "type": "PROMOTION",
            "category": "Marketing",
            "amount": 0.0
        })

    # 5. Smishing Threats (English, Hinglish, Evasion)
    for i in range(num_smishing):
        amt = random.choice([1500, 3450, 4850, 9999, 15000, 25000, 50000])
        loan_amt = random.choice(["5,00,000", "10,00,000", "2,50,000"])
        url = random.choice(MALICIOUS_DOMAINS)
        acc = f"XX{random.randint(1000, 9999)}"
        bank_short = random.choice(["SBI", "HDFC", "ICICI", "Axis", "PNB", "Kotak"])
        
        mode = i % 10
        if mode < 6:
            # Standard English Smishing
            tpl, cat = random.choice(SMISHING_ENGLISH)
            text = tpl.format(bank_short=bank_short, acc=acc, url=url, amount=amt, loan_amount=loan_amt)
        elif mode < 8:
            # Hinglish Smishing
            tpl, cat = random.choice(SMISHING_HINGLISH)
            text = tpl.format(bank_short=bank_short, url=url, amount=amt)
        else:
            # Evasion Attack (Obfuscated spelling)
            tpl, cat = random.choice(SMISHING_ENGLISH)
            text = tpl.format(bank_short=bank_short, acc=acc, url=url, amount=amt, loan_amount=loan_amt)
            evasion_orig, evasion_rep = random.choice(EVASION_PATTERNS)
            text = text.replace(bank_short, evasion_rep).replace("PAN", "P@N").replace("YONO", "Y0N0")
            cat = f"EVASION_{cat}"

        # Sender ID: Scammers use normal 10-digit SIM numbers (70% of the time) or fake alpha headers
        if random.random() < 0.75:
            sender = f"+91{random.randint(6000000000, 9999999999)}"
        else:
            sender = random.choice(["VM-SBIPAN", "VK-YONOKY", "BP-MSEBPY", "DZ-POSTIN", "TX-REWARD", "CP-ELECTRIC"])

        records.append({
            "sender_id": sender,
            "message_text": text,
            "label": "SMISHING",
            "is_smishing": 1,
            "type": "THREAT",
            "category": cat,
            "amount": amt
        })

    random.shuffle(records)
    elapsed = time.time() - t0
    print(f"Done generating {len(records)} records in {elapsed:.2f} seconds.")
    return records

def main():
    records = generate_100k(100000)
    out_dir = os.path.dirname(os.path.abspath(__file__))
    out_path = os.path.join(out_dir, "indian_sms_dataset_100k.csv")
    
    t0 = time.time()
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["sender_id", "message_text", "label", "is_smishing", "type", "category", "amount"])
        writer.writeheader()
        writer.writerows(records)
    write_time = time.time() - t0
    
    file_size_mb = os.path.getsize(out_path) / (1024 * 1024)
    print(f"Saved 1-Lakh dataset to: {out_path}")
    print(f"File Size: {file_size_mb:.2f} MB (Wrote in {write_time:.2f}s)")
    
    ham = sum(1 for r in records if r["is_smishing"] == 0)
    spam = sum(1 for r in records if r["is_smishing"] == 1)
    print(f"Total Breakdown: {ham} Legitimate (HAM) / {spam} Smishing Threats")

if __name__ == "__main__":
    main()
