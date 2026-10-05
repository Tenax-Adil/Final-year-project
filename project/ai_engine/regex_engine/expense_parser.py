"""
Deterministic On-Device Financial SMS Regex Parser
Specialized for Indian Banking & UPI Transaction formats.
Sub-millisecond execution (< 1ms), zero cloud communication, 100% offline.
"""

import re
import time
from typing import Optional, Dict, Any

class IndianExpenseParser:
    def __init__(self):
        # 1. Regex patterns for Amount (Rs., INR, Rs)
        self.amount_patterns = [
            re.compile(r'(?:Rs\.?|INR)\s*([0-9,]+(?:\.[0-9]{1,2})?)', re.IGNORECASE),
            re.compile(r'(?:debited\s+for|credited\s+with|spent|paid)\s+(?:Rs\.?|INR)?\s*([0-9,]+(?:\.[0-9]{1,2})?)', re.IGNORECASE),
            re.compile(r'([0-9,]+(?:\.[0-9]{1,2})?)\s*(?:debited|credited)', re.IGNORECASE),
        ]
        
        # 2. Transaction Type Patterns
        self.debit_pattern = re.compile(r'\b(debited|debit|spent|paid|withdrawn|purchase|transferred\s+to)\b', re.IGNORECASE)
        self.credit_pattern = re.compile(r'\b(credited|credit|received|refunded|deposited|salary)\b', re.IGNORECASE)
        self.otp_pattern = re.compile(r'\b(otp|one\s*time\s*password|secret\s*code|verification\s*code)\b', re.IGNORECASE)

        # 3. Account / Card Ending Digits Patterns
        self.account_patterns = [
            re.compile(r'(?:A/c|Acct|account|Card|ending)\s*(?:no\.?)?\s*(?:ending)?\s*(?:[xX*]*(\d{4}))', re.IGNORECASE),
            re.compile(r'[xX*]{2,}(\d{4})'),
        ]

        # 4. Available Balance Patterns
        self.balance_patterns = [
            re.compile(r'(?:Avl\s+Bal|Total\s+Bal|Bal|Balance|Available\s+limit)(?:\s+is)?(?::)?\s*(?:Rs\.?|INR)?\s*([0-9,]+(?:\.[0-9]{1,2})?)', re.IGNORECASE),
        ]

        # 5. Reference / UPI RRN Patterns
        self.ref_patterns = [
            re.compile(r'(?:UPI\s+Ref\s+(?:No\.?)?|Ref\s+No\.?|Ref:?|RRN:?)\s*([0-9A-Za-z]{8,16})', re.IGNORECASE),
        ]

        # 6. Merchant / Beneficiary Extraction Patterns
        self.merchant_patterns = [
            re.compile(r'(?:towards|at|to|info)\s+([A-Za-z0-9\s&\.\-\_]+?)(?:\s+via|\s+on|\s+using|\.|\bAvl\b|\bBal\b|\bUPI\b)', re.IGNORECASE),
        ]

        # 7. Category Keyword Dictionary
        self.category_keywords = {
            "Food & Dining": ["swiggy", "zomato", "mcdonald", "starbucks", "dominos", "kfc", "cafe", "restaurant", "burger", "pizza", "biryani"],
            "Groceries": ["blinkit", "zepto", "instamart", "bigbasket", "dmart", "spencer", "supermarket", "grocery", "kirana"],
            "Shopping": ["amazon", "flipkart", "myntra", "meesho", "ajio", "nykaa", "tata cliQ", "reliance digital", "croma"],
            "Travel & Fuel": ["uber", "ola", "rapido", "petrol", "hpcl", "bpcl", "iocl", "fuel", "irctc", "makemytrip", "indigo", "metro"],
            "Utilities": ["electricity", "power", "bescom", "mseb", "tata power", "airtel", "jio", "vi", "broadband", "water", "gas", "bill"],
            "Investment": ["zerodha", "groww", "angelone", "upstox", "mutual fund", "sip", "securities", "coinswitch"],
        }

        # 8. Bank Identifier Dictionary
        self.bank_keywords = {
            "HDFC": ["hdfc", "hdfcbk"],
            "SBI": ["sbi", "sbiinb", "state bank"],
            "ICICI": ["icici", "icicib"],
            "AXIS": ["axis", "axisbk"],
            "KOTAK": ["kotak", "kotakb"],
            "PNB": ["pnb", "pnbsms", "punjab national"],
            "BOB": ["bob", "bobsms", "bank of baroda"],
            "PAYTM": ["paytm", "paytmb"],
        }

    def _clean_amount(self, raw_str: str) -> Optional[float]:
        try:
            cleaned = raw_str.replace(',', '').strip()
            return float(cleaned)
        except (ValueError, AttributeError):
            return None

    def _infer_category(self, merchant_name: str, full_text: str) -> str:
        search_target = f"{merchant_name} {full_text}".lower()
        for category, keywords in self.category_keywords.items():
            for kw in keywords:
                if re.search(r'\b' + re.escape(kw) + r'\b', search_target):
                    return category
        return "General"

    def _infer_bank(self, sender_id: str, full_text: str) -> str:
        target = f"{sender_id} {full_text}".lower()
        for bank_name, kws in self.bank_keywords.items():
            for kw in kws:
                if kw in target:
                    return bank_name
        return "UPI/Bank"

    def parse(self, text: str, sender_id: str = "") -> Optional[Dict[str, Any]]:
        """
        Parses an incoming SMS and returns structured JSON or None if non-financial.
        """
        start_time = time.perf_counter()
        
        # Check if message is an OTP
        if self.otp_pattern.search(text) and not self.debit_pattern.search(text):
            return None  # Pure OTP message, ignore for expense tracking

        # 1. Determine Transaction Type
        txn_type = None
        if self.debit_pattern.search(text):
            txn_type = "DEBIT"
        elif self.credit_pattern.search(text):
            txn_type = "CREDIT"
        else:
            return None  # Non-transactional message

        # 2. Extract Amount
        amount = None
        for pattern in self.amount_patterns:
            match = pattern.search(text)
            if match:
                parsed = self._clean_amount(match.group(1))
                if parsed and parsed > 0:
                    amount = parsed
                    break

        if amount is None:
            return None  # Financial transaction must have an amount

        # 3. Extract Account Last Digits
        account_digits = None
        for pattern in self.account_patterns:
            match = pattern.search(text)
            if match:
                account_digits = match.group(1)
                break

        # 4. Extract Available Balance
        balance = None
        for pattern in self.balance_patterns:
            match = pattern.search(text)
            if match:
                balance = self._clean_amount(match.group(1))
                break

        # 5. Extract Reference / UPI Ref
        ref_id = None
        for pattern in self.ref_patterns:
            match = pattern.search(text)
            if match:
                ref_id = match.group(1)
                break

        # 6. Extract Merchant
        merchant = "Unknown Merchant"
        for pattern in self.merchant_patterns:
            match = pattern.search(text)
            if match:
                cand = match.group(1).strip()
                if len(cand) > 1 and not any(w in cand.lower() for w in ["rs", "inr", "a/c", "account"]):
                    merchant = cand
                    break

        # 7. Category & Bank Inference
        category = self._infer_category(merchant, text)
        bank = self._infer_bank(sender_id, text)

        elapsed_ms = (time.perf_counter() - start_time) * 1000.0

        return {
            "is_financial": True,
            "type": txn_type,
            "amount": amount,
            "currency": "INR",
            "bank": bank,
            "account_digits": account_digits,
            "merchant": merchant,
            "category": category,
            "available_balance": balance,
            "reference_id": ref_id,
            "parsing_latency_ms": round(elapsed_ms, 3),
            "raw_text": text
        }
