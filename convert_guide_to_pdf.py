import os
import subprocess
import markdown

base_dir = os.path.dirname(os.path.abspath(__file__))
md_path = os.path.join(base_dir, "COMPLETE_PROJECT_GUIDE.md")
html_path = "/tmp/project_guide.html"
pdf_path = os.path.join(base_dir, "Privacy_Preserving_Financial_AI_Master_Guide.pdf")

with open(md_path, "r", encoding="utf-8") as f:
    md_content = f.read()

# Convert Markdown to HTML with tables, code blocks, etc.
html_body = markdown.markdown(
    md_content,
    extensions=['tables', 'fenced_code', 'toc', 'sane_lists', 'nl2br']
)

full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Privacy-Preserving Financial AI Master Guide</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');

  @page {{
    size: A4;
    margin: 20mm 15mm 20mm 15mm;
    @top-right {{
      content: "Zeal College of Engineering & Research | ECE Department";
      font-family: 'Inter', sans-serif;
      font-size: 8pt;
      color: #64748b;
    }}
    @bottom-center {{
      content: "Page " counter(page);
      font-family: 'Inter', sans-serif;
      font-size: 9pt;
      color: #64748b;
    }}
  }}

  body {{
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    color: #1e293b;
    line-height: 1.6;
    font-size: 10pt;
    margin: 0;
    padding: 0;
  }}

  /* Cover Page */
  .cover-page {{
    page-break-after: always;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    min-height: 90vh;
    padding: 40px 20px;
  }}

  .college-header {{
    font-size: 14pt;
    font-weight: 700;
    color: #0f172a;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-bottom: 5px;
  }}

  .dept-header {{
    font-size: 11pt;
    font-weight: 600;
    color: #2563eb;
    margin-bottom: 25px;
  }}

  .divider-line {{
    width: 80px;
    height: 4px;
    background: #2563eb;
    margin: 20px auto;
    border-radius: 2px;
  }}

  .doc-type {{
    display: inline-block;
    background: #eff6ff;
    color: #1d4ed8;
    border: 1px solid #bfdbfe;
    padding: 6px 16px;
    border-radius: 20px;
    font-size: 9pt;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 20px;
  }}

  .main-title {{
    font-size: 22pt;
    font-weight: 800;
    color: #0f172a;
    line-height: 1.25;
    margin-bottom: 15px;
    max-width: 90%;
  }}

  .sub-title {{
    font-size: 12pt;
    color: #475569;
    margin-bottom: 30px;
  }}

  .meta-box {{
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    padding: 20px 30px;
    width: 80%;
    margin-top: 30px;
    text-align: left;
    font-size: 9.5pt;
  }}

  .meta-box table {{
    width: 100%;
    border-collapse: collapse;
  }}

  .meta-box td {{
    padding: 6px 0;
    border: none !important;
  }}

  .meta-box td.label {{
    font-weight: 600;
    color: #475569;
    width: 35%;
  }}

  .meta-box td.value {{
    color: #0f172a;
  }}

  /* Headings */
  h1 {{
    font-size: 16pt;
    font-weight: 800;
    color: #0f172a;
    border-bottom: 2px solid #2563eb;
    padding-bottom: 6px;
    margin-top: 35px;
    margin-bottom: 15px;
    page-break-after: avoid;
  }}

  h2 {{
    font-size: 13pt;
    font-weight: 700;
    color: #1e3a8a;
    margin-top: 25px;
    margin-bottom: 12px;
    page-break-after: avoid;
  }}

  h3 {{
    font-size: 11pt;
    font-weight: 600;
    color: #334155;
    margin-top: 18px;
    margin-bottom: 8px;
    page-break-after: avoid;
  }}

  h4 {{
    font-size: 10pt;
    font-weight: 600;
    color: #475569;
    margin-top: 14px;
    margin-bottom: 6px;
  }}

  p, li {{
    color: #334155;
    margin-bottom: 8px;
  }}

  /* Code Blocks */
  pre {{
    background: #0f172a !important;
    color: #f8fafc !important;
    padding: 14px 18px;
    border-radius: 6px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 8.5pt;
    line-height: 1.45;
    overflow-x: auto;
    page-break-inside: avoid;
    border: 1px solid #1e293b;
    margin: 14px 0;
  }}

  code {{
    font-family: 'JetBrains Mono', monospace;
    font-size: 8.5pt;
    background: #f1f5f9;
    color: #0f172a;
    padding: 2px 5px;
    border-radius: 4px;
  }}

  pre code {{
    background: transparent !important;
    color: inherit !important;
    padding: 0;
  }}

  /* Tables */
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 16px 0;
    font-size: 8.5pt;
    page-break-inside: avoid;
  }}

  th {{
    background: #1e293b;
    color: #ffffff;
    font-weight: 600;
    text-align: left;
    padding: 8px 10px;
    border: 1px solid #334155;
  }}

  td {{
    padding: 7px 10px;
    border: 1px solid #cbd5e1;
    color: #334155;
  }}

  tr:nth-child(even) {{
    background: #f8fafc;
  }}

  /* Blockquotes / Alerts */
  blockquote {{
    background: #eff6ff;
    border-left: 4px solid #2563eb;
    margin: 14px 0;
    padding: 10px 16px;
    border-radius: 0 6px 6px 0;
    font-size: 9pt;
    color: #1e40af;
  }}

  blockquote p {{
    margin: 4px 0;
    color: #1e40af;
  }}

  blockquote strong {{
    color: #1d4ed8;
  }}

  /* Q&A Callout Cards */
  .qa-block {{
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-left: 4px solid #10b981;
    border-radius: 6px;
    padding: 14px 18px;
    margin: 16px 0;
    page-break-inside: avoid;
  }}

  .qa-block.urgent {{
    border-left-color: #ef4444;
  }}

  ul, ol {{
    padding-left: 22px;
    margin-bottom: 12px;
  }}

  li {{
    margin-bottom: 4px;
  }}

  hr {{
    border: 0;
    height: 1px;
    background: #e2e8f0;
    margin: 25px 0;
  }}
</style>
</head>
<body>

<div class="cover-page">
  <div class="college-header">Zeal College of Engineering and Research, Pune</div>
  <div class="dept-header">Department of Electronics and Computer Engineering (ECE)</div>
  <div class="divider-line"></div>
  <div class="doc-type">BE Final Year Capstone Project — Master Technical Specification</div>
  <div class="main-title">Privacy-Preserving On-Device Financial Intelligence & Hybrid Smishing Detection System</div>
  <div class="sub-title">An Autonomous, 100% Offline Dual-Engine Mobile Security & Expense Platform</div>
  
  <div class="meta-box">
    <table>
      <tr>
        <td class="label">Project Title:</td>
        <td class="value"><strong>Privacy-Preserving On-Device Financial Intelligence & Hybrid Smishing Detection</strong></td>
      </tr>
      <tr>
        <td class="label">Academic Year:</td>
        <td class="value">2026–2027 (BE Final Year)</td>
      </tr>
      <tr>
        <td class="label">Date of Review II:</td>
        <td class="value">October 3, 2026</td>
      </tr>
      <tr>
        <td class="label">Project Guide:</td>
        <td class="value">Department of Electronics and Computer Engineering, ZCOER Pune</td>
      </tr>
      <tr>
        <td class="label">Lead Developer (Adil):</td>
        <td class="value">Edge AI Model Architecture, Google LiteRT Quantization, Threat NLP</td>
      </tr>
      <tr>
        <td class="label">Team Member 2:</td>
        <td class="value">Flutter Cross-Platform UI/UX, Local Encrypted SQLite (SQLCipher)</td>
      </tr>
      <tr>
        <td class="label">Team Member 3:</td>
        <td class="value">Android OS Telephony Listeners, Deterministic Regex Engine, Testing</td>
      </tr>
    </table>
  </div>
</div>

<div class="content-body">
{html_body}
</div>

</body>
</html>
"""

with open(html_path, "w", encoding="utf-8") as f:
    f.write(full_html)

print("HTML document generated at:", html_path)
print("Rendering PDF via headless Chromium...")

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
    print(f"SUCCESS! Master Guide PDF generated at: {pdf_path}")
    print(f"File Size: {size_kb:.2f} KB")
else:
    print("Error during Chromium rendering:")
    print(res.stderr)
