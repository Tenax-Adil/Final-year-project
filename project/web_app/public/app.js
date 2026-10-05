// FinShield Clean Mobile App Controller

const PRESETS = {
  canteen: {
    sender: "VK-HDFCBK",
    body: "Paid Rs.80.00 to Campus Canteen using UPI ref 429381928371. Avl Bal: Rs.14,170.50 - HDFC Bank"
  },
  swiggy: {
    sender: "VK-HDFCBK",
    body: "Your A/c 5678 is debited for Rs.450.00 on 02-Oct-26 towards Swiggy via UPI ref 429381928371. Avl Bal: Rs.13,720.50 - HDFC Bank"
  },
  petrol: {
    sender: "AD-SBIINB",
    body: "Rs 2,890.00 debited from A/c XX1234 on 02/10/26 at HPCL Petrol Pump. Bal: Rs 42,230.00. If not done by you, call 18002586161."
  },
  salary: {
    sender: "AD-PNBSMS",
    body: "Your A/c 3321 is credited with Rs.65,000.00 on 02-Oct-26 by NEFT/Salary from INFOSYS LTD. Total Bal: Rs.1,07,230.00 - Punjab National Bank"
  },
  electricity: {
    sender: "+918877665544",
    body: "Urgent Alert: Your electricity power supply will be disconnected tonight at 9:30 PM due to unpaid previous month bill. Pay immediately via http://tinyurl.com/electricity-bill-pay-mseb"
  },
  paytm: {
    sender: "+916200992462",
    body: "Dear customer your PAY2TMKYC has been expired, It will be blocked within 24 hour, please contact customer Care ph 6200992462 immediately to verify."
  },
  yono: {
    sender: "+919876543210",
    body: "Dear SBI Customer, your YONO account has been suspended due to pending KYC. Click http://sbi-yono-update.top/login.php to update your PAN immediately to avoid permanent deactivation."
  },
  parcel: {
    sender: "+919988776655",
    body: "Sorry, we could not deliver your parcel today. As no one was at home, you must reschedule your delivery here: http://bit.ly/del-track-post"
  }
};

let currentFilter = "All";
let cachedState = null;
let bannerTimer = null;

// Clock
function updateClock() {
  const now = new Date();
  const el = document.getElementById("phone-clock");
  if (el) el.innerText = now.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
}
setInterval(updateClock, 1000);
updateClock();

// Fetch state
async function loadState() {
  try {
    const res = await fetch("/api/state");
    const data = await res.json();
    cachedState = data;
    render(data);
  } catch (err) {
    console.error("State load error:", err);
  }
}

// Master Render
function render(data) {
  // Mode Button
  const isStudent = data.mode === "student";
  const modeBtn = document.getElementById("mode-toggle-btn");
  modeBtn.innerText = isStudent ? "🎓 Student" : "💼 Adult";

  // Spend Card
  document.getElementById("card-spend").innerText = Number(data.total_spend || 0).toLocaleString("en-IN", {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2
  });

  const pct = Math.min(100, data.budget_used_pct || 0);
  const fill = document.getElementById("card-progress");
  fill.style.width = `${pct}%`;
  fill.style.backgroundColor = pct > 100 ? "#ef4444" : pct > 80 ? "#f59e0b" : "#10b981";

  document.getElementById("card-budget-status").innerText = `${data.budget_used_pct}% of ₹${Number(data.monthly_budget).toLocaleString("en-IN")}`;
  document.getElementById("card-remaining").innerText = `₹${Number(data.budget_remaining).toLocaleString("en-IN")} left`;

  // Render Txns
  renderTxns(data.transactions || []);

  // Render Threats
  renderThreats(data.quarantined || []);
}

// Render Txns
function renderTxns(list) {
  const container = document.getElementById("phone-txns-container");
  container.innerHTML = "";

  const filtered = currentFilter === "All" ? list : list.filter(t => t.category === currentFilter);
  document.getElementById("txn-count-badge").innerText = `${filtered.length} items`;

  if (filtered.length === 0) {
    container.innerHTML = `<div style="text-align:center; padding:24px 0; color:#64748b; font-size:12px;">No transactions recorded.</div>`;
    return;
  }

  filtered.forEach(t => {
    const isCredit = t.type === "CREDIT";
    const icon = isCredit ? "💰" : (t.category === "Food & Dining" ? "🍔" : t.category === "Travel & Fuel" ? "⛽" : t.category === "Utilities" ? "⚡" : "🛒");
    const sign = isCredit ? "+" : "-";
    const amtClass = isCredit ? "credit" : "debit";

    const el = document.createElement("div");
    el.className = "txn-card";
    el.innerHTML = `
      <div class="txn-card-left">
        <div class="txn-avatar">${icon}</div>
        <div>
          <div class="txn-name">${escape(t.merchant)}</div>
          <div class="txn-sub">${escape(t.bank)} • ${t.timestamp}</div>
        </div>
      </div>
      <div class="txn-card-right">
        <div class="txn-amt ${amtClass}">${sign}₹${Number(t.amount).toLocaleString("en-IN", { minimumFractionDigits: 2 })}</div>
        <button class="btn-del" onclick="deleteTxn('${t.id}')">✕</button>
      </div>
    `;
    container.appendChild(el);
  });
}

// Render Threats
function renderThreats(list) {
  const container = document.getElementById("phone-threats-container");
  container.innerHTML = "";
  document.getElementById("threat-count-badge").innerText = `${list.length} Blocked`;

  if (list.length === 0) {
    container.innerHTML = `
      <div style="text-align:center; padding:32px 0; color:#64748b; font-size:12px;">
        <span style="font-size:24px; display:block; margin-bottom:4px;">🛡️</span>
        Inbox clear. No active threats.
      </div>
    `;
    return;
  }

  list.forEach(q => {
    const el = document.createElement("div");
    el.className = "threat-card";

    let cvHtml = "";
    if (q.cross_validation && q.cross_validation.matched) {
      cvHtml = `<div class="secret-alert">⚡ Scammer caught! You already paid your bill earlier this month.</div>`;
    }

    el.innerHTML = `
      <div class="threat-sender-row">
        <span class="threat-sender">${escape(q.sender)}</span>
        <div style="display:flex; align-items:center; gap:6px;">
          <span class="threat-badge">${Math.round(q.risk_score * 100)}% Threat</span>
          <button class="btn-del" onclick="deleteThreat('${q.id}')">✕</button>
        </div>
      </div>
      <div class="threat-msg">"${escape(q.body)}"</div>
      ${cvHtml}
      <span style="font-size:10px; color:#64748b;">Notification suppressed • Isolated in sandbox</span>
    `;
    container.appendChild(el);
  });
}

// Switch Phone Views
function switchNav(tab) {
  document.querySelectorAll(".phone-view").forEach(v => v.classList.remove("active"));
  document.querySelectorAll(".phone-nav-btn").forEach(b => b.classList.remove("active"));

  const target = document.getElementById(`view-${tab}`);
  if (target) target.classList.add("active");

  const idx = tab === "ledger" ? 0 : tab === "shield" ? 1 : 2;
  const btns = document.querySelectorAll(".phone-nav-btn");
  if (btns[idx]) btns[idx].classList.add("active");
}

// Category filter
function setFilter(cat) {
  currentFilter = cat;
  document.querySelectorAll(".chip").forEach(c => {
    c.classList.toggle("active", c.innerText === cat || (cat === "Food & Dining" && c.innerText === "Food") || (cat === "Travel & Fuel" && c.innerText === "Travel") || (cat === "Utilities" && c.innerText === "Bills"));
  });
  if (cachedState) renderTxns(cachedState.transactions || []);
}

// Trigger Test SMS
function triggerTest(key) {
  const p = PRESETS[key];
  if (!p) return;
  sendSMS(p.sender, p.body);
}

function handleCustomSend(e) {
  e.preventDefault();
  const sender = document.getElementById("custom-sender").value.trim();
  const body = document.getElementById("custom-body").value.trim();
  if (sender && body) {
    sendSMS(sender, body);
  }
}

// Send SMS to backend
async function sendSMS(sender, body) {
  const statusEl = document.getElementById("live-status-label");
  statusEl.innerText = "Processing on-device...";

  try {
    const res = await fetch("/api/send-sms", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ sender, body })
    });
    const result = await res.json();

    statusEl.innerHTML = `Processed in <strong>${result.latency_ms} ms</strong> • <span style="color:${result.verdict === 'SMISHING_THREAT' ? '#f87171':'#34d399'}">${result.verdict}</span>`;

    if (result.verdict === "SMISHING_THREAT") {
      let desc = result.threat_indicators[0] || "Suspicious phishing SMS";
      if (result.cross_validation && result.cross_validation.matched) {
        desc = "Extortion scam! Your bill was already paid on Sep 12.";
      }
      showBanner("🚨 Threat Blocked", desc, "threat");
      switchNav("shield");
    } else {
      const amt = result.parsed_transaction ? `₹${result.parsed_transaction.amount}` : "Transaction";
      showBanner(`Bank Alert: ${amt}`, `Recorded into your offline ledger (${result.parsed_transaction ? result.parsed_transaction.category : 'General'})`, "safe");
      switchNav("ledger");
    }

    await loadState();
  } catch (err) {
    statusEl.innerText = "Error: " + err.message;
  }
}

// Push Banner Inside Phone
function showBanner(title, sub, type) {
  const banner = document.getElementById("push-banner");
  if (bannerTimer) clearTimeout(bannerTimer);

  banner.className = `push-banner ${type}`;
  document.getElementById("banner-tag").innerText = type === "threat" ? "🛡️ Threat Blocked" : "💬 SMS Recorded";
  document.getElementById("banner-title").innerText = title;
  document.getElementById("banner-sub").innerText = sub;

  banner.classList.remove("hidden");
  bannerTimer = setTimeout(() => {
    banner.classList.add("hidden");
  }, 4500);
}

function hideBanner() {
  document.getElementById("push-banner").classList.add("hidden");
}

// Mode Toggle
async function toggleMode() {
  const newMode = (cachedState && cachedState.mode === "student") ? "adult" : "student";
  try {
    await fetch("/api/set-mode", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ mode: newMode })
    });
    await loadState();
  } catch (e) {
    console.error(e);
  }
}

// Delete
async function deleteTxn(id) {
  await fetch("/api/delete-transaction", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ id })
  });
  loadState();
}

async function deleteThreat(id) {
  await fetch("/api/delete-quarantined", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ id })
  });
  loadState();
}

// Reset
async function resetData() {
  await fetch("/api/reset", { method: "POST" });
  loadState();
  document.getElementById("live-status-label").innerText = "Data reset to default.";
}

function escape(s) {
  if (!s) return "";
  return s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}

// Initial Boot
loadState();
