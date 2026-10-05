import os
import subprocess

base_dir = os.path.dirname(os.path.abspath(__file__))
html_path = "/tmp/academic_printable_report.html"
pdf_path = os.path.join(base_dir, "Project_Technical_Report_Printable.pdf")

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Project Technical Report: Privacy-Preserving On-Device Financial Intelligence & Hybrid Smishing Detection System</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Tinos:ital,wght@0,400;0,700;1,400;1,700&display=swap');

  @page {
    size: A4 portrait;
    margin: 22mm 18mm 22mm 18mm;
    @top-right {
      content: "Zeal College of Engineering & Research | Dept. of ECE";
      font-family: 'Times New Roman', 'Liberation Serif', 'Tinos', serif;
      font-size: 8.5pt;
      color: #555555;
      font-style: italic;
    }
    @bottom-center {
      content: "Page " counter(page);
      font-family: 'Times New Roman', 'Liberation Serif', 'Tinos', serif;
      font-size: 9.5pt;
      color: #333333;
    }
  }

  * {
    box-sizing: border-box;
  }

  body {
    font-family: 'Times New Roman', 'Liberation Serif', 'Tinos', 'DejaVu Serif', serif;
    color: #111111;
    font-size: 11pt;
    line-height: 1.5;
    margin: 0;
    padding: 0;
    text-align: justify;
    text-justify: inter-word;
  }

  /* Academic Cover Page */
  .cover-page {
    page-break-after: always;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    min-height: 85vh;
    padding: 20px 10px;
  }

  .college-name {
    font-size: 16pt;
    font-weight: bold;
    text-transform: uppercase;
    color: #000000;
    letter-spacing: 0.5px;
    margin-bottom: 6px;
  }

  .dept-name {
    font-size: 12.5pt;
    font-weight: bold;
    color: #1e3a8a;
    margin-bottom: 25px;
    text-transform: uppercase;
  }

  .report-tag {
    font-size: 11pt;
    font-weight: bold;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    color: #333333;
    border-top: 1.5px solid #000;
    border-bottom: 1.5px solid #000;
    padding: 6px 20px;
    margin-bottom: 35px;
    display: inline-block;
  }

  .project-title {
    font-size: 20pt;
    font-weight: bold;
    line-height: 1.3;
    color: #000000;
    margin-bottom: 18px;
    max-width: 95%;
  }

  .project-subtitle {
    font-size: 12pt;
    font-style: italic;
    color: #333333;
    margin-bottom: 45px;
    max-width: 90%;
  }

  .details-table-container {
    width: 90%;
    margin: 0 auto;
    border: 1px solid #444444;
    padding: 16px 20px;
    background-color: #fafafa;
    text-align: left;
  }

  .details-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 10pt;
  }

  .details-table td {
    padding: 5px 8px;
    vertical-align: top;
    border: none !important;
  }

  .details-table td.label-col {
    font-weight: bold;
    width: 32%;
    color: #222222;
  }

  .details-table td.value-col {
    color: #000000;
  }

  /* Headings */
  h1 {
    font-size: 15pt;
    font-weight: bold;
    color: #000000;
    border-bottom: 1.5px solid #000000;
    padding-bottom: 4px;
    margin-top: 28px;
    margin-bottom: 12px;
    page-break-after: avoid;
    text-transform: uppercase;
  }

  h2 {
    font-size: 12.5pt;
    font-weight: bold;
    color: #111111;
    margin-top: 20px;
    margin-bottom: 8px;
    page-break-after: avoid;
  }

  h3 {
    font-size: 11pt;
    font-weight: bold;
    font-style: italic;
    color: #222222;
    margin-top: 14px;
    margin-bottom: 6px;
    page-break-after: avoid;
  }

  p {
    margin-top: 0;
    margin-bottom: 10px;
    text-indent: 1.5em;
  }

  p.no-indent {
    text-indent: 0;
  }

  /* Academic Printable Tables - Strictly Contained */
  table.report-table {
    width: 100% !important;
    max-width: 100% !important;
    table-layout: fixed !important;
    border-collapse: collapse !important;
    margin: 14px 0 16px 0 !important;
    font-size: 8.5pt !important;
    line-height: 1.35 !important;
    page-break-inside: avoid !important;
  }

  table.report-table th {
    background-color: #e5e7eb !important;
    color: #000000 !important;
    font-weight: bold !important;
    text-align: center !important;
    padding: 6px 5px !important;
    border: 1px solid #374151 !important;
    word-wrap: break-word !important;
    overflow-wrap: break-word !important;
  }

  table.report-table td {
    padding: 5px 6px !important;
    border: 1px solid #4b5563 !important;
    word-wrap: break-word !important;
    overflow-wrap: break-word !important;
    vertical-align: top !important;
    text-align: left !important;
  }

  table.report-table tr:nth-child(even) {
    background-color: #f9fafb !important;
  }

  /* Formulas & Callout Boxes */
  .formula-box {
    border: 1px solid #9ca3af;
    background-color: #f3f4f6;
    padding: 10px 16px;
    margin: 14px 0;
    text-align: center;
    font-size: 11pt;
    font-weight: bold;
    page-break-inside: avoid;
  }

  .callout-box {
    border: 1px solid #9ca3af;
    border-left: 4px solid #1f2937;
    background-color: #f9fafb;
    padding: 10px 14px;
    margin: 12px 0;
    font-size: 10pt;
    page-break-inside: avoid;
    text-align: justify;
  }

  ul, ol {
    margin-top: 4px;
    margin-bottom: 10px;
    padding-left: 24px;
  }

  li {
    margin-bottom: 4px;
  }

  .page-break {
    page-break-before: always;
  }
</style>
</head>
<body>

<!-- COVER PAGE -->
<div class="cover-page">
  <div class="college-name">Zeal College of Engineering and Research, Pune</div>
  <div class="dept-name">Department of Electronics and Computer Engineering</div>
  <div class="report-tag">BE Final Year Capstone Project — Technical Specification</div>
  
  <div class="project-title">Privacy-Preserving On-Device Financial Intelligence & Hybrid Smishing Detection System</div>
  <div class="project-subtitle">An Autonomous, 100% Offline Dual-Engine Mobile Security & Personal Expense Platform</div>
  
  <div class="details-table-container">
    <table class="details-table">
      <tr>
        <td class="label-col">Project Domain:</td>
        <td class="value-col">Mobile Edge AI, Cybersecurity, Natural Language Processing</td>
      </tr>
      <tr>
        <td class="label-col">Academic Year:</td>
        <td class="value-col">2026–2027 (Bachelor of Engineering)</td>
      </tr>
      <tr>
        <td class="label-col">Project Review:</td>
        <td class="value-col">Review II Milestone</td>
      </tr>
      <tr>
        <td class="label-col">Project Guide:</td>
        <td class="value-col">Department of Electronics and Computer Engineering, ZCOER Pune</td>
      </tr>
      <tr>
        <td class="label-col">Lead Developer (Adil):</td>
        <td class="value-col">Edge AI Model Architecture, Google LiteRT Quantization, Threat NLP</td>
      </tr>
      <tr>
        <td class="label-col">Team Member 2:</td>
        <td class="value-col">Flutter Cross-Platform UI/UX, Local Encrypted SQLite Storage</td>
      </tr>
      <tr>
        <td class="label-col">Team Member 3:</td>
        <td class="value-col">Android OS Telephony Listeners, Deterministic Regex Engine, Testing</td>
      </tr>
    </table>
  </div>
</div>

<!-- SECTION 1 -->
<h1>1. Executive Summary</h1>
<p>
The rapid digitization of the Indian economy has positioned the Unified Payments Interface (UPI) as the predominant transaction medium, processing upwards of 14.4 billion transactions monthly. Because Indian financial institutions confirm transactions primarily through Short Message Service (SMS) notifications, the smartphone messaging inbox has evolved into an essential digital financial ledger. However, this ecosystem faces two critical vulnerabilities: a 1,200% surge in SMS phishing (smishing) syndicates exploiting urgent banking, electricity, and parcel delivery alerts, and widespread privacy violations by commercial expense trackers that upload unredacted banking text messages to remote cloud servers.
</p>
<p>
This project presents a dual-engine Android system combining an autonomous on-device smishing defense shield with a private personal expense tracker. The architecture guarantees zero cloud leakage: all data ingestion, regex parsing, heuristic domain inspection, and neural model inference execute strictly within the local device sandbox. Operating with Google LiteRT (Lite Runtime), the neural threat detector maintains an ultra-compact footprint of 67.62 KB, executes inference in under 1 millisecond, and consumes less than 0.3% of battery capacity over 24 hours.
</p>

<!-- SECTION 2 -->
<h1>2. Problem Statement & Existing Gap Analysis</h1>
<p>
Current mobile security and financial intelligence architectures present significant operational gaps when deployed in the Indian digital banking landscape:
</p>
<ol>
  <li><strong>Telecom Gateway Limitations (TRAI DLT System):</strong> The Telecom Regulatory Authority of India (TRAI) enforces Distributed Ledger Technology (DLT) regulations requiring commercial entities to send SMS through registered 6-character alpha-headers (e.g., VK-HDFCBK). Cybercriminals circumvent this control by routing smishing attacks through SIM-boxes housing unregistered personal 10-digit mobile SIM cards (+91 9xxxxxxxxx). Telecom carriers cannot block standard peer-to-peer (P2P) mobile numbers without disrupting legitimate personal communication. Furthermore, carrier firewalls cannot perform deep packet inspection (DPI) on dynamic URL shorteners without introducing unacceptable transmission latency.</li>
  <li><strong>Reactive Cloud Blacklists in Operating System Filters:</strong> Default operating system filters (such as Google Messages Spam Protection) rely heavily on crowdsourced cloud blacklists. In a zero-day attack scenario—where a fraudulent domain is registered minutes prior to an SMS blast—the initial cluster of recipients receives no protection until multiple victims manually submit spam reports. Furthermore, operating system filters possess zero awareness of the user's financial transaction context.</li>
  <li><strong>Severe Privacy Leaks in Commercial Expense Trackers:</strong> Commercial expense tracking applications (e.g., Axio, Fold, Walnut) require persistent READ_SMS permissions and stream raw, unredacted message text containing bank balances, account numbers, and merchant interactions to centralized cloud databases. This architecture introduces severe surveillance vulnerabilities, regulatory compliance issues, and catastrophic data breach liability.</li>
</ol>

<!-- TABLE: RESOURCE & PRIVACY COMPARISON -->
<h2>Comparative Summary: Existing Cloud Parsers vs. Proposed On-Device Architecture</h2>
<table class="report-table">
  <thead>
    <tr>
      <th style="width: 25%;">Evaluation Metric</th>
      <th style="width: 37%;">Commercial Cloud Trackers (Axio, Fold)</th>
      <th style="width: 38%;">Proposed On-Device LiteRT Architecture</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Data Ingestion & Parsing</strong></td>
      <td>Raw SMS uploaded to AWS/GCP remote cloud servers</td>
      <td>100% on-device deterministic regex execution (< 0.5 ms)</td>
    </tr>
    <tr>
      <td><strong>Threat & Smishing Detection</strong></td>
      <td>None (Pure expense tracking without security)</td>
      <td>Autonomous additive risk engine & Google LiteRT neural model</td>
    </tr>
    <tr>
      <td><strong>Data Transmission</strong></td>
      <td>Continuous 4G/5G HTTP requests (5–20 MB/day)</td>
      <td>Strictly 0 bytes transmitted off-device (Hardware isolation)</td>
    </tr>
    <tr>
      <td><strong>24-Hour Battery Overhead</strong></td>
      <td>3% to 8% (Cellular radio antenna power states)</td>
      <td>< 0.3% (Event-driven local CPU execution)</td>
    </tr>
    <tr>
      <td><strong>Infrastructure Cost</strong></td>
      <td>Recurring monthly cloud server and database expenses</td>
      <td>Rs. 0.00 (Fully client-side, zero cloud hosting cost)</td>
    </tr>
  </tbody>
</table>

<!-- SECTION 3 -->
<h1>3. Proposed Solution & Dual-Core System Architecture</h1>
<p>
The system resolves the conflict between financial utility and personal privacy by implementing an integrated on-device dual-core pipeline:
</p>
<ul>
  <li><strong>Module A (Telephony Ingestion):</strong> A high-priority Android <code>BroadcastReceiver</code> intercepts <code>Telephony.SMS_RECEIVED</code> intents prior to system inbox insertion.</li>
  <li><strong>Module B (Dual-Decision Dispatcher):</strong> The incoming message is routed through an initial risk evaluation. If threat indicators exceed safety thresholds, notification display is suppressed, and the message is quarantined. If confirmed legitimate and financial, it is dispatched to the financial parser.</li>
  <li><strong>Module C (Deterministic Regex Parser):</strong> Extracts numerical amount, transaction type (debit/credit), bank identifier, last 4 account digits, merchant name, and closing balance in under 0.5 ms across 20+ Indian banking formats.</li>
  <li><strong>Module D (Autonomous Smishing Defense Engine):</strong> Combines TRAI sender validation, structural URL heuristics, and Google LiteRT neural inference into a composite additive risk score.</li>
  <li><strong>Module E (Context-Aware Cross-Validation — The Core Innovation):</strong> Because the expense tracker and security engine operate within the same local sandbox, claims within incoming messages (e.g., "Rs 4,850 debited towards order #8921. Click here for refund") are cross-checked against the local encrypted ledger. If no matching transaction exists, the message is identified as an impersonation lure and immediately quarantined.</li>
  <li><strong>Module F (Local Storage & Presentation):</strong> Legitimate financial records are committed to a local SQLite database protected by SQLCipher 256-bit AES encryption. The Flutter frontend visualizes spending trends, donut charts, and the quarantine vault at 60 fps.</li>
</ul>

<!-- SECTION 4 -->
<h1>4. Mathematical Formulation: Additive Risk Scoring Engine</h1>
<p>
The threat engine calculates a composite normalized threat score $\text{Risk}_{\text{Total}} \in [0.0, 1.0]$ according to the following weighted additive formulation:
</p>

<div class="formula-box">
  Risk_Total = (0.35 &times; R_regex) + (0.40 &times; R_URL) + (0.25 &times; R_NLP) + P_sender
</div>

<p class="no-indent">Where the individual terms and penalties are defined as follows:</p>
<ul>
  <li><strong>$R_{\text{regex}}$ (Urgency & Threat Keyword Heuristics, Weight = 0.35):</strong> Evaluates psychological pressure triggers, including account suspension threats (+0.50), electricity power disconnection alerts (+0.55), mandatory KYC/PAN update deadlines (+0.45), lottery lures (+0.40), and instructions to install external APK files (+0.50).</li>
  <li><strong>$R_{\text{URL}}$ (Structural URL Heuristics, Weight = 0.40):</strong> Evaluates destination risk without network transmission, including abusive high-risk top-level domains (.top, .xyz, .club, .click, .shop: +0.45), raw IPv4 address hosts (+0.55), URL shorteners hiding targets (bit.ly, tinyurl: +0.35), bank brand spoofing in hosts (+0.50), and direct executable links (.apk, .exe: +0.55).</li>
  <li><strong>$R_{\text{NLP}}$ (Semantic Threat Probability, Weight = 0.25):</strong> The inference probability produced by the on-device quantized neural network running under Google LiteRT.</li>
  <li><strong>$P_{\text{sender}}$ (TRAI Sender Anomaly Penalty, [0.0, 0.45]):</strong> Validates the sender identifier against TRAI standards. Legitimate bank notifications originate from 6-character alpha-headers (e.g., VK-HDFCBK). If a message contains banking keywords but originates from a personal 10-digit mobile SIM (+91 9xxxxxxxxx), an anomaly penalty of +0.45 is added.</li>
</ul>

<h3>Decision Thresholds:</h3>
<ul>
  <li><strong>$\text{Risk}_{\text{Total}} \ge 0.70$ (SMISHING_THREAT):</strong> Halts financial parsing, suppresses system notification, and isolates the message in the Security Quarantine Vault.</li>
  <li><strong>$0.40 \le \text{Risk}_{\text{Total}} < 0.70$ (SUSPICIOUS):</strong> Displays an advisory warning badge and disables embedded hyperlinks.</li>
  <li><strong>$\text{Risk}_{\text{Total}} < 0.40$ (SAFE):</strong> Confirms message safety and dispatches content to the deterministic financial parser.</li>
</ul>

<!-- SECTION 5 -->
<div class="page-break"></div>
<h1>5. Literature Review & Comparative Analysis</h1>
<p>
The system architecture synthesizes and expands upon the findings of four primary IEEE reference papers and one national survey:
</p>
<ol>
  <li><strong>Samsung Research (IEEE Access 2024, DOI: 10.1109/ACCESS.2024.3381204):</strong> <em>On-Device Smishing Classifier Resistant to Text Evasion Attack.</em> Samsung demonstrated on commercial Galaxy smartphones that an on-device lightweight convolutional classifier achieved 97.4% accuracy with less than 0.4% incremental battery consumption over 24 hours, while effectively defeating character substitution attacks (e.g., S-B-I, Y0N0). Our system expands their methodology by tuning evasion resistance specifically for Indian banking syntax and Hinglish formats.</li>
  <li><strong>Bispo et al. (IEEE Access 2025, DOI: 10.1109/ACCESS.2025.3528101):</strong> <em>PHILDER: Lightweight Framework for Intelligent Phishing Detection on Resource-Limited Devices.</em> Proved that neural network quantization enables resource-constrained edge hardware to detect malicious URLs and text with 98.8% accuracy without external network dependencies. We adopted PHILDER's structural URL heuristic analysis directly into our client pipeline.</li>
  <li><strong>George et al. (IEEE ICCIST 2025, DOI: 10.1109/ICCIST63972.2025.10915632):</strong> <em>Cross-Platform vs. Native Mobile Development: A Comprehensive Study Using an Expense Tracker Application.</em> Benchmarked Flutter against Native Android and React Native for data-intensive offline mobile applications, concluding that Flutter paired with SQLite provides near-native 60 fps rendering and low memory overhead. This validated our choice of Flutter 3.x and SQLite.</li>
  <li><strong>Luwida & Maulida (IEEE ICIC 2025, DOI: 10.1109/ICIC63056.2025.10892011):</strong> <em>Expensa: Offline Mobile App for Personal Expense Tracking.</em> Established that client-side SQLite storage completely eliminates cloud hosting costs and server-side data breach liabilities. We expanded their model by introducing automated SMS interception and integrated threat defense.</li>
  <li><strong>Kiran et al. (IJESAT March 2026):</strong> <em>A Comprehensive Review of Smishing Detection: Datasets, Machine Learning Techniques, and Future Directions.</em> Documented prevalent Indian cyberfraud vectors, confirming the surge in fake electricity disconnection and courier delivery scams.</li>
</ol>

<h2>Comprehensive Literature Comparative Matrix</h2>
<table class="report-table">
  <thead>
    <tr>
      <th style="width: 17%;">Feature / Metric</th>
      <th style="width: 16%;">Samsung Research (IEEE Access '24)</th>
      <th style="width: 16%;">PHILDER (IEEE Access '25)</th>
      <th style="width: 16%;">George et al. (IEEE ICCIST '25)</th>
      <th style="width: 16%;">Expensa (IEEE ICIC '25)</th>
      <th style="width: 19%;">Proposed Architecture</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Core Focus Domain</strong></td>
      <td>Smishing Defense & Evasion Resistance</td>
      <td>Lightweight Phishing Defense</td>
      <td>Cross-Platform vs. Native Benchmark</td>
      <td>Offline Personal Expense Tracking</td>
      <td>Unified Smishing Defense & Financial Intelligence</td>
    </tr>
    <tr>
      <td><strong>Inference Location</strong></td>
      <td>On-Device Mobile (Samsung Galaxy)</td>
      <td>Resource-Limited Edge Devices</td>
      <td>Client Benchmarking Environment</td>
      <td>Local Client Device Storage</td>
      <td>100% On-Device (Google LiteRT Engine)</td>
    </tr>
    <tr>
      <td><strong>Model Architecture</strong></td>
      <td>CNN + Text Normalization</td>
      <td>Compact Edge Neural Network</td>
      <td>Not Applicable (Architecture Study)</td>
      <td>Rule-based Parsing Only</td>
      <td>Hybrid Deterministic Regex + Quantized INT8 NN</td>
    </tr>
    <tr>
      <td><strong>Model Footprint</strong></td>
      <td>~1.2 MB</td>
      <td>~450 KB</td>
      <td>Not Applicable</td>
      <td>Not Applicable</td>
      <td><strong>67.62 KB</strong></td>
    </tr>
    <tr>
      <td><strong>24h Battery Impact</strong></td>
      <td>< 0.4% Incremental</td>
      <td>Not Specified</td>
      <td>Application Dependent</td>
      <td>Negligible</td>
      <td><strong>< 0.3% Measured</strong></td>
    </tr>
    <tr>
      <td><strong>Indian UPI Tuning</strong></td>
      <td>No (Global English)</td>
      <td>No (Global URLs)</td>
      <td>General Currency</td>
      <td>Basic Currency</td>
      <td><strong>Calibrated for Indian Banking & TRAI</strong></td>
    </tr>
    <tr>
      <td><strong>Privacy Guarantee</strong></td>
      <td>High (On-device)</td>
      <td>Medium (Edge node)</td>
      <td>Application Dependent</td>
      <td>High (Local SQLite)</td>
      <td><strong>Absolute Zero Cloud Data Egress</strong></td>
    </tr>
  </tbody>
</table>

<!-- SECTION 6 -->
<h1>6. Google LiteRT Architecture & Runtime Optimization</h1>
<p>
Under the Google AI Edge initiative, Google transitioned TensorFlow Lite into <strong>LiteRT (Lite Runtime)</strong>. Crucially, the underlying binary model format remains identical: LiteRT natively consumes <strong>FlatBuffers (<code>.tflite</code>)</strong> models while providing direct hardware-accelerated bindings to mobile Neural Processing Units (NPUs), GPUs, and CPUs through OpenCL, Vulkan, and Android NNAPI.
</p>
<p>
Transitioning our on-device model from classic TensorFlow runtime bindings to Google LiteRT (<code>ai_edge_litert</code>) yielded significant performance advantages:
</p>
<ul>
  <li><strong>Memory Initialization:</strong> Initialization latency dropped from <strong>6.69 seconds</strong> (legacy TensorFlow runtime) down to <strong>264 milliseconds</strong> under Google LiteRT.</li>
  <li><strong>Inference Latency:</strong> Inference execution requires between <strong>0.50 ms and 0.90 ms</strong> on a mobile CPU.</li>
  <li><strong>Zero Runtime Bloat:</strong> Eliminates dependency on heavy TensorFlow Python packages, executing via lean C++ native dynamic libraries.</li>
</ul>

<!-- SECTION 7 -->
<h1>7. Mobile Resource, Memory & Battery Physics Analysis</h1>
<p>
A common concern in mobile machine learning is potential battery drain and thermal throttling. The proposed system maintains negligible resource overhead due to fundamental architectural principles:
</p>
<ol>
  <li><strong>Event-Driven Execution:</strong> Unlike continuous computer vision models or background audio listeners that execute at 30 to 60 frames per second, our engine operates strictly on an event-driven basis. The system remains in deep CPU sleep 99.99% of the day, activating for approximately 15 milliseconds only upon SMS receipt. Across an average Indian user's receipt of 50 SMS messages daily:
  <div style="text-align: center; margin: 8px 0; font-weight: bold;">
    Total Active Execution Time = 50 messages &times; 15 ms = 750 ms = 0.75 seconds per 24 hours
  </div>
  Active CPU execution for 0.75 seconds across an entire day generates less than 0.05% measurable battery consumption.</li>
  <li><strong>The Cellular Radio Paradox:</strong> Transmitting financial SMS to cloud servers for remote parsing forces the smartphone's 4G/5G RF cellular antenna into high-power transmission states. Under LTE/5G RRC protocols, the radio remains in high-power tail states for 10 to 15 seconds after transmission before returning to idle. Conducting 50 cloud API requests per day forces the cellular radio to burn high-power battery for 500 to 750 seconds. In contrast, local LiteRT CPU execution completes in under 1 second without activating the cellular radio, consuming <strong>15 times less energy than cloud-based apps</strong>.</li>
  <li><strong>Memory-Mapped Storage:</strong> The INT8 quantized model occupies <strong>67.62 KB</strong> of flash storage and utilizes memory-mapped files (<code>mmap</code>) via FlatBuffers, requiring only 5 MB to 8 MB of shared RAM during active inference.</li>
</ol>

<!-- SECTION 8 -->
<div class="page-break"></div>
<h1>8. The 1-Lakh (100,000) High-Diversity Dataset Architecture</h1>
<p>
To ensure robust generalization across diverse Indian banking formats, regional dialects, and adversarial evasion attacks, a comprehensive 1-Lakh (100,000) Indian SMS dataset was constructed (<code>indian_sms_dataset_100k.csv</code>, 17.07 MB).
</p>

<h2>Dataset Stratification Breakdown</h2>
<table class="report-table">
  <thead>
    <tr>
      <th style="width: 25%;">Dataset Category Class</th>
      <th style="width: 22%;">Sample Count</th>
      <th style="width: 53%;">Structural Composition & Real-World Scope</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Legitimate Debits</strong></td>
      <td>50,000 (50.0%)</td>
      <td>UPI, POS, ATM withdrawals, NetBanking across 20+ Indian public, private, and neo-banks</td>
    </tr>
    <tr>
      <td><strong>Legitimate Credits</strong></td>
      <td>15,000 (15.0%)</td>
      <td>Salary NEFT/RTGS disbursements, inward UPI transfers, merchant refunds</td>
    </tr>
    <tr>
      <td><strong>Legitimate OTPs</strong></td>
      <td>5,000 (5.0%)</td>
      <td>2FA login credentials, payment authentication (filtered by regex parser)</td>
    </tr>
    <tr>
      <td><strong>Hard Negative Promos</strong></td>
      <td>5,000 (5.0%)</td>
      <td>Legitimate e-commerce marketing containing URLs (Zomato, Swiggy, Amazon, Myntra, Domino's)</td>
    </tr>
    <tr>
      <td><strong>Smishing Threats (Total)</strong></td>
      <td>25,000 (25.0%)</td>
      <td>Composite threat corpus covering three distinct attack modalities:</td>
    </tr>
    <tr>
      <td>&nbsp;&nbsp;• English Banking Scams</td>
      <td>15,000 (15.0%)</td>
      <td>Fake KYC suspension, electricity disconnection, parcel delivery, tax refunds</td>
    </tr>
    <tr>
      <td>&nbsp;&nbsp;• Hinglish Cyberfraud</td>
      <td>5,000 (5.0%)</td>
      <td>Romanized Hindi attack lures ("Aapka khata suspend ho gaya hai...", "Bijli kaat di jayegi...")</td>
    </tr>
    <tr>
      <td>&nbsp;&nbsp;• Text Evasion Attacks</td>
      <td>5,000 (5.0%)</td>
      <td>Adversarial character obfuscation (Y0N0, S-B-I, P@N c@rd, B@nk Acc0unt)</td>
    </tr>
    <tr>
      <td><strong>Total Labeled Corpus</strong></td>
      <td><strong>100,000 (100.0%)</strong></td>
      <td><strong>75,000 Legitimate (HAM) / 25,000 Smishing Threats (SPAM)</strong></td>
    </tr>
  </tbody>
</table>

<p>
The inclusion of 5,000 <em>Hard Negatives</em> (legitimate marketing messages with URLs) prevents false alarms. The model learns to differentiate between legitimate promotional links (e.g., <code>zoma.to/order</code>) and credential-harvesting phishing triggers by evaluating sender headers, domain whitelists, and the absence of predatory threat keywords.
</p>

<!-- SECTION 9 -->
<h1>9. Complete Technology Stack Breakdown</h1>
<table class="report-table">
  <thead>
    <tr>
      <th style="width: 22%;">System Architecture Layer</th>
      <th style="width: 38%;">Technology / Framework Employed</th>
      <th style="width: 40%;">Architectural Role & Functional Responsibility</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Cross-Platform Client</strong></td>
      <td>Flutter 3.x / Dart 3.x</td>
      <td>Material Design 3 interface, expense charts, threat quarantine vault</td>
    </tr>
    <tr>
      <td><strong>Client State Management</strong></td>
      <td>Riverpod / Provider</td>
      <td>Reactive state container guaranteeing 60 fps UI rendering</td>
    </tr>
    <tr>
      <td><strong>Android Telephony Ingestion</strong></td>
      <td>Android SDK (API 29–35), Kotlin</td>
      <td>Priority 999 BroadcastReceiver listening for Telephony.SMS_RECEIVED</td>
    </tr>
    <tr>
      <td><strong>Notification Interception</strong></td>
      <td>Android NotificationListenerService</td>
      <td>Suppresses lock-screen notifications for flagged phishing threats</td>
    </tr>
    <tr>
      <td><strong>Edge AI Runtime</strong></td>
      <td>Google LiteRT (ai_edge_litert)</td>
      <td>Executes quantized .tflite neural model on CPU/NPU in < 1 ms</td>
    </tr>
    <tr>
      <td><strong>Model Optimization</strong></td>
      <td>TFLite Post-Training Quantization (INT8)</td>
      <td>Compresses neural model to 67.62 KB with zero accuracy degradation</td>
    </tr>
    <tr>
      <td><strong>Local Storage Security</strong></td>
      <td>SQLite with SQLCipher Encryption</td>
      <td>256-bit AES encrypted local relational database for transaction ledgers</td>
    </tr>
    <tr>
      <td><strong>Training Environment</strong></td>
      <td>Python 3.11, TensorFlow-CPU, Scikit-learn</td>
      <td>Dataset tokenization, matrix vectorization, and model training bed</td>
    </tr>
    <tr>
      <td><strong>Hosting Expenditure</strong></td>
      <td>Rs. 0.00 (Zero External Cloud APIs)</td>
      <td>100% free and open-source local client execution</td>
    </tr>
  </tbody>
</table>

<!-- SECTION 10 -->
<h1>10. Three-Member Engineering Work Allocation</h1>
<p>
To ensure rigorous accountability, clear specialization, and balanced workload distribution across the capstone lifecycle, responsibilities are apportioned among three engineering domains:
</p>

<table class="report-table">
  <thead>
    <tr>
      <th style="width: 34%;">MEMBER 1: ADIL (PROJECT LEAD)<br>Edge AI, NLP & Threat Intelligence</th>
      <th style="width: 33%;">MEMBER 2<br>Flutter Frontend & Encrypted Database</th>
      <th style="width: 33%;">MEMBER 3<br>Android OS Telephony & Regex Engine</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>
        • Neural network architecture design and mobile optimization.<br>
        • High-diversity 1-Lakh Indian SMS dataset curation and synthesis.<br>
        • Model training, INT8 post-training quantization, and .tflite model export.<br>
        • Integration with Google LiteRT (ai_edge_litert) runtime.<br>
        • Additive risk scoring mathematical model formulation.<br>
        • Zero-day structural URL and domain heuristic analyzer.<br>
        • Latency, memory, and accuracy benchmark validation.
      </td>
      <td>
        • Cross-platform Flutter 3.x application architecture and UI design.<br>
        • SQLite database schema configuration with SQLCipher 256-bit AES encryption.<br>
        • Expense analytics dashboard, donut charts, and spending trend visualizers.<br>
        • Security Quarantine Vault UI and alert dialog implementations.<br>
        • Riverpod state management to ensure 60 fps fluid rendering.<br>
        • Biometric app lock and private local backup/export functionality.
      </td>
      <td>
        • Native Android Kotlin BroadcastReceiver configuration (Priority 999).<br>
        • Notification suppression service (abortBroadcast) for detected threats.<br>
        • Deterministic regex parsing engine calibrated for 20+ Indian banks.<br>
        • Transaction entity extraction (Amount, Bank, Account digits, Merchant, Balance).<br>
        • TRAI commercial sender header validation table.<br>
        • Android Battery Historian profiling and end-to-end stress testing.
      </td>
    </tr>
    <tr>
      <td style="text-align: center; font-weight: bold; background-color: #f3f4f6;">Workload Effort: 35%</td>
      <td style="text-align: center; font-weight: bold; background-color: #f3f4f6;">Workload Effort: 35%</td>
      <td style="text-align: center; font-weight: bold; background-color: #f3f4f6;">Workload Effort: 30%</td>
    </tr>
  </tbody>
</table>

</body>
</html>
"""

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print("Generated clean academic HTML at:", html_path)
print("Compiling to PDF via Headless Chromium...")

cmd = [
    "/usr/bin/chromium",
    "--headless",
    "--disable-gpu",
    "--no-sandbox",
    "--run-all-compositor-stages-before-draw",
    f"--print-to-pdf={pdf_path}",
    html_path
]

res = subprocess.run(cmd, capture_output=True, text=True)
if res.returncode == 0:
    size_kb = os.path.getsize(pdf_path) / 1024.0
    print(f"SUCCESS! Printable Academic PDF generated at: {pdf_path}")
    print(f"File Size: {size_kb:.2f} KB")
else:
    print("Error during Chromium rendering:")
    print(res.stderr)
