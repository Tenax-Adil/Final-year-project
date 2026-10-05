"""
TRAI Sender ID Validator
India's Telecom Regulatory Authority (TRAI) mandates:
Legitimate commercial/transactional SMS headers consist of:
- 2-character Prefix (Telecom circle & operator e.g., VK, AD, JM, BZ, VM)
- Hyphen or separator
- 6-character Alpha Header (e.g., HDFCBK, SBIINB, ICICIB, AXISBK, KOTAKB, PNBSMS, PAYTMB)
"""

import re
from typing import Dict, Any

class SenderHeaderValidator:
    def __init__(self):
        # Known legitimate 6-character bank and service headers
        self.trusted_bank_headers = {
            "HDFCBK", "SBIINB", "SBIPSG", "ICICIB", "AXISBK", "KOTAKB",
            "PNBSMS", "BOBSMS", "PAYTMB", "CANBNK", "UBISMS", "INDBNK",
            "GPAYIN", "PHNPAY", "CREDIN", "AMZPIN", "FLPKRT", "SWIGGY", "ZOMATO"
        }
        
        # TRAI format regex: e.g. VK-HDFCBK, AD-SBIINB, VM-ICICIB
        self.trai_pattern = re.compile(r'^[A-Z]{2}[-\s]?[A-Z0-9]{6}$', re.IGNORECASE)
        # 10-digit mobile number pattern: +919876543210 or 9876543210
        self.phone_pattern = re.compile(r'^(?:\+91|91)?[6-9]\d{9}$')

    def validate(self, sender_id: str) -> Dict[str, Any]:
        sender = sender_id.strip()
        
        # 1. If sender is a 10-digit normal mobile number claiming to send bank SMS
        if self.phone_pattern.match(sender):
            return {
                "is_trai_compliant": False,
                "is_personal_number": True,
                "is_whitelisted_bank": False,
                "anomaly_penalty": 0.45,
                "reason": "Message received from a personal 10-digit mobile number, not an official bank header"
            }

        # 2. Check TRAI 2-letter + 6-letter format
        clean_sender = sender.replace("-", "").replace(" ", "").upper()
        if len(clean_sender) == 8:
            prefix = clean_sender[:2]
            header = clean_sender[2:]
            if header in self.trusted_bank_headers:
                return {
                    "is_trai_compliant": True,
                    "is_personal_number": False,
                    "is_whitelisted_bank": True,
                    "anomaly_penalty": 0.0,
                    "reason": f"Verified official banking header: {header} ({prefix})"
                }
            else:
                return {
                    "is_trai_compliant": True,
                    "is_personal_number": False,
                    "is_whitelisted_bank": False,
                    "anomaly_penalty": 0.20,
                    "reason": f"Commercial header format, but unverified organization code: {header}"
                }

        # 3. Unrecognized format
        return {
            "is_trai_compliant": False,
            "is_personal_number": False,
            "is_whitelisted_bank": False,
            "anomaly_penalty": 0.35,
            "reason": f"Non-standard sender identifier: {sender}"
        }
