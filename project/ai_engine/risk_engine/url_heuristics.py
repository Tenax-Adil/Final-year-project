"""
URL & Domain Threat Heuristics Analyzer
Extracts and computes threat score R_URL based on:
- Suspicious Top-Level Domains (.top, .xyz, .club, .live, etc.)
- Raw IP Address Hostnames (e.g., http://192.168.1.10/)
- URL Shorteners (bit.ly, tinyurl.com, etc.)
- Bank Brand Typosquatting / Impersonation (sbi-yono, hdfc-card, etc.)
- Executable / Malicious Dropper File Extensions (.apk, .exe, .zip)
"""

import re
from urllib.parse import urlparse
from typing import List, Dict, Any

class URLHeuristicAnalyzer:
    def __init__(self):
        # Regex to detect URLs in SMS text
        self.url_regex = re.compile(
            r'(?:https?:\/\/|www\.)[^\s<>"]+|(?:\b[a-zA-Z0-9-]+\.(?:top|xyz|club|click|work|live|shop|vip|apk|site|online)\b[^\s<>"]*)',
            re.IGNORECASE
        )
        
        # High-risk TLDs heavily abused by smishing syndicates
        self.suspicious_tlds = {
            ".top", ".xyz", ".club", ".click", ".work", ".live",
            ".shop", ".vip", ".site", ".online", ".gq", ".tk", ".ml", ".cf", ".ru", ".cn"
        }
        
        # Known URL shorteners often hiding phishing destinations
        self.url_shorteners = {
            "bit.ly", "tinyurl.com", "is.gd", "t.co", "cutt.ly", "rb.gy", "goo.gl", "ow.ly"
        }
        
        # Indian Banking & Government brand keywords frequently targeted
        self.target_brands = [
            "sbi", "yono", "hdfc", "icici", "axis", "kotak", "pnb", "bob", "paytm",
            "incometax", "pan", "aadhaar", "speedpost", "mseb", "electricity", "epfo"
        ]

    def extract_urls(self, text: str) -> List[str]:
        return self.url_regex.findall(text)

    def analyze(self, text: str) -> Dict[str, Any]:
        urls = self.extract_urls(text)
        if not urls:
            return {
                "has_url": False,
                "url_count": 0,
                "risk_score": 0.0,
                "reasons": []
            }

        max_risk = 0.0
        reasons = []

        for raw_url in urls:
            url_to_parse = raw_url if raw_url.startswith(("http://", "https://")) else "http://" + raw_url
            try:
                parsed = urlparse(url_to_parse)
                netloc = parsed.netloc.lower()
                path = parsed.path.lower()
            except Exception:
                netloc = url_to_parse.lower()
                path = ""

            current_url_risk = 0.35  # Base penalty for containing a link in an SMS

            # 1. Check for Raw IP Address (High Threat APK Dropper / Phishing Node)
            if re.match(r'^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}(?::\d+)?$', netloc):
                current_url_risk += 0.55
                reasons.append(f"Host is a raw IP address ({netloc})")

            # 2. Check for High-Risk TLD
            for tld in self.suspicious_tlds:
                if netloc.endswith(tld):
                    current_url_risk += 0.45
                    reasons.append(f"Abusive high-risk TLD detected: {tld}")
                    break

            # 3. Check for URL Shorteners
            for shortener in self.url_shorteners:
                if shortener in netloc:
                    current_url_risk += 0.35
                    reasons.append(f"URL shortener detected hiding target: {shortener}")
                    break

            # 4. Check for Brand Impersonation / Typosquatting
            for brand in self.target_brands:
                if brand in netloc:
                    # Legitimate domains usually are exactly sbi.co.in, hdfcbank.com, icicibank.com
                    legitimate_domains = [f"{brand}.co.in", f"{brand}bank.com", f"{brand}.com", f"{brand}.gov.in"]
                    if not any(netloc == leg or netloc.endswith("." + leg) for leg in legitimate_domains):
                        current_url_risk += 0.50
                        reasons.append(f"Brand spoofing detected in host: '{brand}' in {netloc}")
                        break

            # 5. Check for Suspicious File Extensions (.apk, .exe)
            if any(path.endswith(ext) for ext in [".apk", ".exe", ".zip", ".scr"]):
                current_url_risk += 0.55
                reasons.append(f"Direct download link to dangerous executable file in SMS")

            max_risk = max(max_risk, min(1.0, current_url_risk))

        return {
            "has_url": True,
            "url_count": len(urls),
            "urls": urls,
            "risk_score": round(max_risk, 3),
            "reasons": reasons
        }
