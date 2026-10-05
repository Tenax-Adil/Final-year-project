import os

html_code = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>FinShield — On-Device Financial Intelligence & Defense</title>
  <style>
    /* ==========================================================================
       FINSHIELD ZERO-FAIL EMBEDDED SYSTEM STYLESHEET
       ========================================================================== */
    *, *::before, *::after {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      -webkit-font-smoothing: antialiased;
    }

    body {
      font-family: -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
      background-color: #070a12;
      background-image: 
        radial-gradient(circle at 20% 20%, rgba(56, 189, 248, 0.08) 0%, transparent 45%),
        radial-gradient(circle at 80% 80%, rgba(99, 102, 241, 0.08) 0%, transparent 45%);
      color: #f1f5f9;
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 30px 20px;
    }

    /* Main Container */
    .app-layout {
      display: flex;
      flex-direction: row;
      align-items: center;
      justify-content: center;
      gap: 40px;
      max-width: 960px;
      width: 100%;
    }

    @media (max-width: 860px) {
      .app-layout {
        flex-direction: column;
      }
    }

    /* ==========================================================================
       REALISTIC SMARTPHONE MOCKUP
       ========================================================================== */
    .phone-wrapper {
      position: relative;
    }

    /* Hardware Buttons */
    .hw-button {
      position: absolute;
      background: #1e293b;
      border-radius: 4px;
    }
    .hw-mute { left: -14px; top: 110px; width: 4px; height: 30px; }
    .hw-vol-up { left: -14px; top: 160px; width: 4px; height: 50px; }
    .hw-vol-down { left: -14px; top: 225px; width: 4px; height: 50px; }
    .hw-power { right: -14px; top: 175px; width: 4px; height: 65px; }

    .phone-chassis {
      width: 375px;
      height: 760px;
      background: #000000;
      border-radius: 50px;
      border: 11px solid #1a2333;
      outline: 2px solid #334155;
      box-shadow: 
        0 25px 60px -15px rgba(0, 0, 0, 0.9),
        0 0 45px rgba(56, 189, 248, 0.12),
        inset 0 0 4px rgba(255, 255, 255, 0.15);
      position: relative;
      display: flex;
      flex-direction: column;
      overflow: hidden;
    }

    /* Status Bar */
    .status-bar {
      height: 44px;
      background: #000000;
      padding: 0 26px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 13px;
      font-weight: 600;
      color: #ffffff;
      z-index: 50;
      user-select: none;
    }

    /* Dynamic Island */
    .dynamic-island {
      width: 105px;
      height: 25px;
      background: #000000;
      border-radius: 20px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 0 10px;
      position: relative;
      transition: all 0.35s cubic-bezier(0.175, 0.885, 0.32, 1.275);
      border: 1px solid rgba(255, 255, 255, 0.08);
    }

    .island-camera {
      width: 10px;
      height: 10px;
      background: #0f172a;
      border-radius: 50%;
      border: 1.5px solid #1e293b;
    }

    .island-sensor {
      width: 6px;
      height: 6px;
      background: #0f172a;
      border-radius: 50%;
    }

    /* Dynamic Island Expanded State */
    .dynamic-island.expanded-safe {
      width: 220px;
      background: #064e3b;
      border-color: #10b981;
    }
    .dynamic-island.expanded-threat {
      width: 220px;
      background: #7f1d1d;
      border-color: #ef4444;
    }

    .island-content {
      display: none;
      font-size: 11px;
      font-weight: 700;
      color: #ffffff;
      white-space: nowrap;
    }
    .dynamic-island.expanded-safe .island-content,
    .dynamic-island.expanded-threat .island-content {
      display: block;
    }

    /* Push Notification Popup Banner */
    .ios-notification {
      position: absolute;
      top: 50px;
      left: 12px;
      right: 12px;
      background: rgba(15, 23, 42, 0.95);
      border-radius: 18px;
      padding: 12px 14px;
      box-shadow: 0 16px 36px rgba(0, 0, 0, 0.8), 0 0 0 1px rgba(255, 255, 255, 0.1);
      backdrop-filter: blur(25px);
      z-index: 100;
      display: flex;
      flex-direction: column;
      gap: 4px;
      transition: transform 0.35s cubic-bezier(0.16, 1, 0.3, 1), opacity 0.3s ease;
      cursor: pointer;
    }

    .ios-notification.hidden {
      transform: translateY(-130%);
      opacity: 0;
      pointer-events: none;
    }

    .ios-notification.safe {
      border-left: 4px solid #10b981;
    }

    .ios-notification.threat {
      border-left: 4px solid #ef4444;
      background: rgba(30, 10, 15, 0.95);
    }

    .notif-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 11px;
      color: #94a3b8;
      font-weight: 600;
    }

    .notif-title {
      font-size: 13px;
      font-weight: 700;
      color: #ffffff;
    }

    .notif-body {
      font-size: 11.5px;
      color: #cbd5e1;
      line-height: 1.35;
    }

    /* Screen Main Area */
    .phone-screen {
      flex: 1;
      display: flex;
      flex-direction: column;
      background: #0b0f19;
      position: relative;
      overflow-y: auto;
      overflow-x: hidden;
      scrollbar-width: none;
    }
    .phone-screen::-webkit-scrollbar {
      display: none;
    }

    /* App Header */
    .app-header {
      padding: 14px 18px 10px;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    .app-brand {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .brand-title {
      font-size: 17px;
      font-weight: 800;
      color: #ffffff;
      letter-spacing: -0.3px;
    }

    .brand-pill {
      font-size: 9px;
      font-weight: 700;
      background: rgba(16, 185, 129, 0.15);
      color: #10b981;
      padding: 2px 7px;
      border-radius: 10px;
      border: 1px solid rgba(16, 185, 129, 0.3);
      display: flex;
      align-items: center;
      gap: 4px;
    }
    .brand-pill::before {
      content: "";
      width: 5px;
      height: 5px;
      background: #10b981;
      border-radius: 50%;
    }

    .header-actions {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .persona-badge {
      background: #1e293b;
      border: 1px solid #334155;
      color: #e2e8f0;
      font-size: 11.5px;
      font-weight: 700;
      padding: 5px 11px;
      border-radius: 14px;
      cursor: pointer;
      transition: all 0.2s;
    }
    .persona-badge:hover {
      background: #334155;
      border-color: #64748b;
    }

    .add-btn {
      width: 28px;
      height: 28px;
      background: #2563eb;
      border: none;
      border-radius: 50%;
      color: #ffffff;
      font-size: 16px;
      font-weight: 700;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: transform 0.2s;
    }
    .add-btn:hover {
      transform: scale(1.08);
      background: #3b82f6;
    }

    /* Views / Tabs */
    .tab-view {
      display: none;
      flex-direction: column;
      padding: 0 16px 70px;
      gap: 14px;
    }
    .tab-view.active {
      display: flex;
    }

    /* Spend Card */
    .spend-hero {
      background: linear-gradient(135deg, #131b2e 0%, #0d1527 100%);
      border: 1px solid #1e293b;
      border-radius: 24px;
      padding: 18px 20px;
      display: flex;
      flex-direction: column;
      gap: 10px;
      box-shadow: 0 10px 25px rgba(0, 0, 0, 0.4);
    }

    .spend-label-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 11px;
      font-weight: 700;
      color: #94a3b8;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }

    .spend-val {
      font-size: 32px;
      font-weight: 800;
      color: #ffffff;
      letter-spacing: -0.8px;
    }

    .progress-bar-bg {
      height: 8px;
      background: #1e293b;
      border-radius: 6px;
      overflow: hidden;
    }

    .progress-bar-fill {
      height: 100%;
      background: #10b981;
      border-radius: 6px;
      transition: width 0.4s ease, background-color 0.4s ease;
    }

    .spend-footer-row {
      display: flex;
      justify-content: space-between;
      font-size: 11.5px;
      font-weight: 600;
      color: #94a3b8;
    }

    .spend-remaining-val {
      color: #10b981;
      font-weight: 700;
    }

    /* Category Filter Chips */
    .chips-row {
      display: flex;
      gap: 6px;
      overflow-x: auto;
      scrollbar-width: none;
      padding-bottom: 2px;
    }
    .chips-row::-webkit-scrollbar {
      display: none;
    }

    .chip {
      background: #131b2e;
      border: 1px solid #1e293b;
      color: #94a3b8;
      font-size: 11.5px;
      font-weight: 600;
      padding: 6px 12px;
      border-radius: 12px;
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.2s;
    }
    .chip.active {
      background: #2563eb;
      color: #ffffff;
      border-color: #3b82f6;
    }

    /* Transactions Section */
    .section-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 12px;
      font-weight: 700;
      color: #94a3b8;
      padding: 0 2px;
    }

    .txn-list {
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .txn-card {
      background: #131b2e;
      border: 1px solid #1e293b;
      border-radius: 16px;
      padding: 12px 14px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      transition: transform 0.2s, border-color 0.2s;
    }
    .txn-card:hover {
      border-color: #334155;
    }

    .txn-left {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .txn-icon {
      width: 38px;
      height: 38px;
      border-radius: 12px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 18px;
      background: #1e293b;
    }

    .txn-merchant {
      font-size: 13.5px;
      font-weight: 700;
      color: #ffffff;
      margin-bottom: 2px;
    }

    .txn-meta {
      font-size: 11px;
      color: #64748b;
      font-weight: 500;
    }

    .txn-right {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .txn-amt {
      font-size: 14px;
      font-weight: 800;
    }
    .txn-amt.debit { color: #f1f5f9; }
    .txn-amt.credit { color: #10b981; }

    .del-btn {
      background: transparent;
      border: none;
      color: #475569;
      font-size: 14px;
      cursor: pointer;
      padding: 2px;
      transition: color 0.2s;
    }
    .del-btn:hover {
      color: #ef4444;
    }

    /* Shield View */
    .shield-status-card {
      background: rgba(16, 185, 129, 0.08);
      border: 1px solid rgba(16, 185, 129, 0.25);
      border-radius: 20px;
      padding: 16px;
      display: flex;
      align-items: center;
      gap: 14px;
    }

    .shield-icon-big {
      font-size: 32px;
    }

    .shield-title {
      font-size: 14px;
      font-weight: 800;
      color: #10b981;
    }

    .shield-sub {
      font-size: 11.5px;
      color: #94a3b8;
      margin-top: 2px;
    }

    .threat-card {
      background: #17111b;
      border: 1px solid rgba(239, 68, 68, 0.3);
      border-radius: 16px;
      padding: 14px;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .threat-card-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
    }

    .threat-sender {
      font-size: 12px;
      font-weight: 700;
      color: #fca5a5;
    }

    .threat-score-pill {
      background: rgba(239, 68, 68, 0.2);
      border: 1px solid #ef4444;
      color: #f87171;
      font-size: 10px;
      font-weight: 800;
      padding: 2px 7px;
      border-radius: 8px;
    }

    .threat-body-quote {
      font-size: 12px;
      color: #e2e8f0;
      background: rgba(0, 0, 0, 0.3);
      padding: 8px 10px;
      border-radius: 8px;
      line-height: 1.35;
    }

    .secret-sauce-alert {
      background: rgba(245, 158, 11, 0.15);
      border: 1px solid rgba(245, 158, 11, 0.4);
      color: #fbbf24;
      font-size: 11px;
      font-weight: 600;
      padding: 7px 10px;
      border-radius: 8px;
      line-height: 1.3;
    }

    /* Engine View */
    .metrics-2x2 {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 10px;
    }

    .metric-tile {
      background: #131b2e;
      border: 1px solid #1e293b;
      border-radius: 16px;
      padding: 14px;
      display: flex;
      flex-direction: column;
      gap: 4px;
    }

    .metric-label {
      font-size: 10px;
      font-weight: 700;
      color: #94a3b8;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }

    .metric-num {
      font-size: 20px;
      font-weight: 800;
      color: #38bdf8;
    }

    .metric-desc {
      font-size: 10.5px;
      color: #64748b;
    }

    .pipeline-card {
      background: #131b2e;
      border: 1px solid #1e293b;
      border-radius: 16px;
      padding: 14px;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .pipeline-step {
      display: flex;
      align-items: flex-start;
      gap: 10px;
      font-size: 11.5px;
      color: #cbd5e1;
      line-height: 1.35;
    }

    .step-num {
      width: 20px;
      height: 20px;
      background: #2563eb;
      border-radius: 50%;
      color: #ffffff;
      font-size: 11px;
      font-weight: 800;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    /* Bottom Navigation Bar */
    .phone-bottom-nav {
      position: absolute;
      bottom: 0;
      left: 0;
      right: 0;
      height: 60px;
      background: rgba(11, 15, 25, 0.95);
      border-top: 1px solid #1e293b;
      backdrop-filter: blur(20px);
      display: flex;
      align-items: center;
      justify-content: space-around;
      z-index: 40;
    }

    .nav-btn {
      background: transparent;
      border: none;
      color: #64748b;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 3px;
      font-size: 10.5px;
      font-weight: 700;
      cursor: pointer;
      position: relative;
      transition: color 0.2s;
    }
    .nav-btn.active {
      color: #38bdf8;
    }

    .nav-icon {
      font-size: 18px;
    }

    .nav-badge {
      position: absolute;
      top: -2px;
      right: 4px;
      background: #ef4444;
      color: #ffffff;
      font-size: 9px;
      font-weight: 800;
      width: 15px;
      height: 15px;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    /* Bottom Sheet Modal for Add Expense */
    .sheet-backdrop {
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      bottom: 0;
      background: rgba(0, 0, 0, 0.7);
      backdrop-filter: blur(4px);
      z-index: 120;
      display: none;
      align-items: flex-end;
    }
    .sheet-backdrop.active {
      display: flex;
    }

    .sheet-modal {
      background: #131b2e;
      border-top: 1px solid #334155;
      border-radius: 24px 24px 0 0;
      padding: 20px;
      width: 100%;
      display: flex;
      flex-direction: column;
      gap: 12px;
      box-shadow: 0 -10px 30px rgba(0, 0, 0, 0.8);
    }

    .sheet-title-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 15px;
      font-weight: 800;
      color: #ffffff;
    }

    .sheet-input {
      background: #0b0f19;
      border: 1px solid #1e293b;
      border-radius: 12px;
      padding: 10px 14px;
      font-size: 13px;
      color: #ffffff;
      outline: none;
    }
    .sheet-input:focus {
      border-color: #3b82f6;
    }

    .sheet-submit-btn {
      background: #2563eb;
      border: none;
      color: #ffffff;
      font-weight: 700;
      font-size: 13px;
      padding: 12px;
      border-radius: 12px;
      cursor: pointer;
      transition: background 0.2s;
    }
    .sheet-submit-btn:hover {
      background: #3b82f6;
    }

    /* ==========================================================================
       SIMULATOR CONTROL DOCK (RIGHT SIDE)
       ========================================================================== */
    .simulator-dock {
      width: 380px;
      background: #111827;
      border: 1px solid #1e293b;
      border-radius: 28px;
      padding: 22px;
      display: flex;
      flex-direction: column;
      gap: 18px;
      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.6);
    }

    .dock-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    .dock-title {
      font-size: 16px;
      font-weight: 800;
      color: #ffffff;
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .dock-sub {
      font-size: 11px;
      color: #94a3b8;
      margin-top: 2px;
    }

    /* Persona Switch Buttons */
    .persona-selector {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
      background: #0b0f19;
      padding: 4px;
      border-radius: 14px;
      border: 1px solid #1e293b;
    }

    .persona-tab {
      background: transparent;
      border: none;
      padding: 8px;
      border-radius: 10px;
      font-size: 12px;
      font-weight: 700;
      color: #94a3b8;
      cursor: pointer;
      transition: all 0.2s;
    }
    .persona-tab.active {
      background: #1e293b;
      color: #ffffff;
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.4);
    }

    /* Simulator Button Grid */
    .sim-section-label {
      font-size: 11px;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      display: flex;
      align-items: center;
      gap: 6px;
    }
    .sim-section-label.safe-label { color: #34d399; }
    .sim-section-label.threat-label { color: #f87171; }

    .sim-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
    }

    .sim-btn {
      background: #131b2e;
      border: 1px solid #1e293b;
      border-radius: 12px;
      padding: 10px 12px;
      color: #e2e8f0;
      font-size: 12px;
      font-weight: 700;
      text-align: left;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 8px;
      transition: all 0.2s;
    }
    .sim-btn:hover {
      transform: translateY(-1px);
    }

    .sim-btn.safe-btn:hover {
      background: rgba(16, 185, 129, 0.15);
      border-color: #10b981;
      color: #a7f3d0;
    }

    .sim-btn.threat-btn:hover {
      background: rgba(239, 68, 68, 0.15);
      border-color: #ef4444;
      color: #fca5a5;
    }

    /* Custom Message Box */
    .custom-box {
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .custom-input {
      background: #0b0f19;
      border: 1px solid #1e293b;
      border-radius: 10px;
      padding: 8px 12px;
      font-size: 12px;
      color: #ffffff;
      outline: none;
    }
    .custom-input:focus {
      border-color: #3b82f6;
    }

    .send-msg-btn {
      background: #2563eb;
      border: none;
      color: #ffffff;
      font-weight: 700;
      font-size: 12.5px;
      padding: 10px;
      border-radius: 10px;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      transition: background 0.2s;
    }
    .send-msg-btn:hover {
      background: #3b82f6;
    }

    /* Live Telemetry Footer */
    .dock-footer {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding-top: 10px;
      border-top: 1px solid #1e293b;
      font-size: 11px;
    }

    .status-text {
      color: #94a3b8;
      font-weight: 600;
    }

    .dock-links {
      display: flex;
      gap: 10px;
    }

    .dock-link-btn {
      background: transparent;
      border: none;
      color: #64748b;
      font-size: 11px;
      cursor: pointer;
      font-weight: 600;
      transition: color 0.2s;
    }
    .dock-link-btn:hover {
      color: #cbd5e1;
    }

  </style>
</head>
<body>

  <div class="app-layout">

    <!-- ==================== LEFT: SMARTPHONE MOCKUP ==================== -->
    <div class="phone-wrapper">
      <!-- Physical Side Hardware Buttons -->
      <div class="hw-button hw-mute"></div>
      <div class="hw-button hw-vol-up"></div>
      <div class="hw-button hw-vol-down"></div>
      <div class="hw-button hw-power"></div>

      <div class="phone-chassis">

        <!-- Status Bar -->
        <div class="status-bar">
          <span id="phone-clock">9:41</span>
          
          <!-- Dynamic Island -->
          <div class="dynamic-island" id="dynamic-island">
            <div class="island-sensor"></div>
            <div class="island-content" id="island-content"></div>
            <div class="island-camera"></div>
          </div>

          <span>5G &bull; 100% 🔋</span>
        </div>

        <!-- Drop-down Push Notification Banner -->
        <div class="ios-notification hidden" id="ios-notification" onclick="handleNotificationClick()">
          <div class="notif-header">
            <span id="notif-app-name">FinShield Engine</span>
            <span>now</span>
          </div>
          <div class="notif-title" id="notif-title">Notification Title</div>
          <div class="notif-body" id="notif-body">Body content goes here...</div>
        </div>

        <!-- Phone Screen Content -->
        <div class="phone-screen">

          <!-- App Top Header -->
          <div class="app-header">
            <div class="app-brand">
              <span style="font-size:18px;">🛡️</span>
              <div>
                <div class="brand-title">FinShield</div>
                <div class="brand-pill">OFFLINE AI</div>
              </div>
            </div>

            <div class="header-actions">
              <button class="persona-badge" id="phone-persona-badge" onclick="togglePersona()">
                🎓 Student
              </button>
              <button class="add-btn" onclick="openAddSheet()" title="Add Cash Expense">+</button>
            </div>
          </div>

          <!-- TAB 1: EXPENSES -->
          <div class="tab-view active" id="tab-expenses">
            <!-- Spend Hero Card -->
            <div class="spend-hero">
              <div class="spend-label-row">
                <span>Monthly Spend</span>
                <span>Oct 2026</span>
              </div>
              <div class="spend-val">₹<span id="total-spend-text">0.00</span></div>
              <div class="progress-bar-bg">
                <div class="progress-bar-fill" id="spend-progress-fill" style="width: 25%;"></div>
              </div>
              <div class="spend-footer-row">
                <span id="budget-status-text">25% of ₹6,000</span>
                <span class="spend-remaining-val" id="budget-remaining-text">₹4,500 left</span>
              </div>
            </div>

            <!-- Category Filter Chips -->
            <div class="chips-row">
              <button class="chip active" onclick="filterCategory('All')">All</button>
              <button class="chip" onclick="filterCategory('Food & Dining')">🍔 Food</button>
              <button class="chip" onclick="filterCategory('Travel & Fuel')">⛽ Travel</button>
              <button class="chip" onclick="filterCategory('Utilities')">⚡ Bills</button>
              <button class="chip" onclick="filterCategory('Groceries')">🛒 Groceries</button>
              <button class="chip" onclick="filterCategory('Education')">📚 Study</button>
            </div>

            <!-- Transactions Section -->
            <div class="section-header">
              <span>Recent Transactions</span>
              <span id="txn-count-badge">0 items</span>
            </div>

            <div class="txn-list" id="txn-list-container">
              <!-- Rendered dynamically -->
            </div>
          </div>

          <!-- TAB 2: SHIELD (SECURITY) -->
          <div class="tab-view" id="tab-shield">
            <div class="shield-status-card">
              <div class="shield-icon-big">🛡️</div>
              <div>
                <div class="shield-title">Neural Firewall Active</div>
                <div class="shield-sub">LiteRT INT8 running on-device. Zero cloud leakage.</div>
              </div>
            </div>

            <div class="section-header">
              <span>Quarantined Threats</span>
              <span id="quarantine-count-badge" style="color:#f87171;">0 Blocked</span>
            </div>

            <div class="txn-list" id="threat-list-container">
              <!-- Rendered dynamically -->
            </div>
          </div>

          <!-- TAB 3: ENGINE (AI SPECS) -->
          <div class="tab-view" id="tab-engine">
            <div class="metrics-2x2">
              <div class="metric-tile">
                <span class="metric-label">Accuracy</span>
                <span class="metric-num" style="color:#34d399;">96.55%</span>
                <span class="metric-desc">82k real SMS corpus</span>
              </div>
              <div class="metric-tile">
                <span class="metric-label">Speed</span>
                <span class="metric-num">0.028 ms</span>
                <span class="metric-desc">LiteRT INT8 on-device</span>
              </div>
              <div class="metric-tile">
                <span class="metric-label">Model Size</span>
                <span class="metric-num">126 KB</span>
                <span class="metric-desc">Full offline footprint</span>
              </div>
              <div class="metric-tile">
                <span class="metric-label">Privacy</span>
                <span class="metric-num" style="color:#a855f7;">100%</span>
                <span class="metric-desc">Zero cloud uploads</span>
              </div>
            </div>

            <div class="pipeline-card">
              <div style="font-size:12.5px; font-weight:800; color:#ffffff;">How FinShield Works</div>
              
              <div class="pipeline-step">
                <div class="step-num">1</div>
                <div><strong>Local LiteRT Classifier:</strong> Scans incoming SMS using a quantized neural network running entirely inside offline memory.</div>
              </div>

              <div class="pipeline-step">
                <div class="step-num">2</div>
                <div><strong>Ledger Cross-Check:</strong> Verifies claims against your local spending history to unmask fake electricity & exam fee demands.</div>
              </div>

              <div class="pipeline-step">
                <div class="step-num">3</div>
                <div><strong>Zero-Notification Drop:</strong> Fraudulent messages are quietly quarantined into the sandbox without ringing your phone.</div>
              </div>
            </div>
          </div>

        </div>

        <!-- Bottom Sheet Modal for Add Expense -->
        <div class="sheet-backdrop" id="add-sheet-backdrop" onclick="closeAddSheet(event)">
          <div class="sheet-modal" onclick="event.stopPropagation()">
            <div class="sheet-title-row">
              <span>Add Cash Expense</span>
              <button onclick="closeAddSheet()" style="background:transparent; border:none; color:#94a3b8; font-size:16px; cursor:pointer;">✕</button>
            </div>
            <input type="text" id="sheet-merchant" class="sheet-input" placeholder="Merchant (e.g. Chai & Samosa)" required>
            <input type="number" id="sheet-amount" class="sheet-input" placeholder="Amount in ₹ (e.g. 50)" required>
            <select id="sheet-category" class="sheet-input">
              <option value="Food & Dining">Food & Dining</option>
              <option value="Travel & Fuel">Travel & Commute</option>
              <option value="Utilities">Bills & Utilities</option>
              <option value="Groceries">Groceries</option>
              <option value="Education">Education & Books</option>
            </select>
            <button class="sheet-submit-btn" onclick="submitManualExpense()">Save Expense</button>
          </div>
        </div>

        <!-- Phone Bottom Navigation Bar -->
        <div class="phone-bottom-nav">
          <button class="nav-btn active" id="nav-expenses" onclick="switchPhoneTab('expenses')">
            <span class="nav-icon">💳</span>
            <span>Expenses</span>
          </button>
          <button class="nav-btn" id="nav-shield" onclick="switchPhoneTab('shield')">
            <span class="nav-icon">🛡️</span>
            <span>Shield</span>
            <span class="nav-badge" id="nav-shield-badge" style="display:none;">0</span>
          </button>
          <button class="nav-btn" id="nav-engine" onclick="switchPhoneTab('engine')">
            <span class="nav-icon">⚡</span>
            <span>AI Specs</span>
          </button>
        </div>

      </div>
    </div>


    <!-- ==================== RIGHT: SIMULATOR CONTROL DOCK ==================== -->
    <div class="simulator-dock">
      
      <div class="dock-header">
        <div>
          <div class="dock-title">
            <span>📲</span> SMS Simulator
          </div>
          <div class="dock-sub">Simulate incoming SMS alerts to test on-device AI</div>
        </div>
      </div>

      <!-- Persona Switcher -->
      <div class="persona-selector">
        <button class="persona-tab active" id="dock-persona-student" onclick="setPersona('student')">
          🎓 Student (₹6k)
        </button>
        <button class="persona-tab" id="dock-persona-adult" onclick="setPersona('adult')">
          💼 Adult (₹25k)
        </button>
      </div>

      <!-- Section 1: Valid Bank SMS -->
      <div style="display:flex; flex-direction:column; gap:8px;">
        <div class="sim-section-label safe-label">
          <span>✓</span> Legitimate Bank Alerts
        </div>
        <div class="sim-grid">
          <button class="sim-btn safe-btn" onclick="triggerPreset('canteen')">
            🥪 Canteen (₹80)
          </button>
          <button class="sim-btn safe-btn" onclick="triggerPreset('swiggy')">
            🍔 Swiggy (₹450)
          </button>
          <button class="sim-btn safe-btn" onclick="triggerPreset('petrol')">
            ⛽ Petrol (₹2,890)
          </button>
          <button class="sim-btn safe-btn" onclick="triggerPreset('salary')">
            💼 Salary (+₹65k)
          </button>
        </div>
      </div>

      <!-- Section 2: Attack Scenarios -->
      <div style="display:flex; flex-direction:column; gap:8px;">
        <div class="sim-section-label threat-label">
          <span>✕</span> Scam & Phishing Attacks
        </div>
        <div class="sim-grid">
          <button class="sim-btn threat-btn" onclick="triggerPreset('electricity')">
            ⚡ Power Cut Scam
          </button>
          <button class="sim-btn threat-btn" onclick="triggerPreset('paytm')">
            🚨 PayTM KYC Scam
          </button>
          <button class="sim-btn threat-btn" onclick="triggerPreset('yono')">
            🏦 SBI YONO Scam
          </button>
          <button class="sim-btn threat-btn" onclick="triggerPreset('parcel')">
            📦 Fake Post Scam
          </button>
        </div>
      </div>

      <!-- Section 3: Custom SMS -->
      <div class="custom-box">
        <div style="font-size:11px; font-weight:700; color:#94a3b8;">Custom Test Message</div>
        <input type="text" id="custom-sender" class="custom-input" placeholder="Sender ID (e.g. VK-HDFCBK)" value="VK-KOTAKB">
        <input type="text" id="custom-text" class="custom-input" placeholder="Message body..." value="Paid Rs.120 to Campus Cafe via UPI.">
        <button class="send-msg-btn" onclick="sendCustomSMS()">
          <span>📨</span> Send SMS to Phone
        </button>
      </div>

      <!-- Live Telemetry Status Bar -->
      <div class="dock-footer">
        <span class="status-text" id="live-telemetry-text">Status: Ready</span>
        <div class="dock-links">
          <button class="dock-link-btn" onclick="exportCSV()">Export CSV</button>
          <button class="dock-link-btn" onclick="resetAllData()">Reset</button>
        </div>
      </div>

    </div>

  </div>

  <!-- ==================== LOGIC & SCRIPT ==================== -->
  <script>
    const PRESETS = {
      canteen: {
        sender: 'VK-HDFCBK',
        body: 'Paid Rs.80.00 to Campus Canteen using UPI ref 429381928371. Avl Bal: Rs.14,170.50 - HDFC Bank'
      },
      swiggy: {
        sender: 'VK-HDFCBK',
        body: 'Your A/c 5678 is debited for Rs.450.00 on 02-Oct-26 towards Swiggy via UPI ref 429381928371. Avl Bal: Rs.13,720.50 - HDFC Bank'
      },
      petrol: {
        sender: 'AD-SBIINB',
        body: 'Rs 2,890.00 debited from A/c XX1234 on 02/10/26 at HPCL Petrol Pump. Bal: Rs 42,230.00. If not done by you, call 18002586161.'
      },
      salary: {
        sender: 'AD-PNBSMS',
        body: 'Your A/c 3321 is credited with Rs.65,000.00 on 02-Oct-26 by NEFT/Salary from INFOSYS LTD. Total Bal: Rs.1,07,230.00 - Punjab National Bank'
      },
      electricity: {
        sender: '+918877665544',
        body: 'Urgent Alert: Your electricity power supply will be disconnected tonight at 9:30 PM due to unpaid previous month bill. Pay immediately via http://tinyurl.com/electricity-bill-pay-mseb'
      },
      paytm: {
        sender: '+916200992462',
        body: 'Dear customer your PAY2TMKYC has been expired, It will be blocked within 24 hour, please contact customer Care ph 6200992462 immediately to verify.'
      },
      yono: {
        sender: '+919876543210',
        body: 'Dear SBI Customer, your YONO account has been suspended due to pending KYC. Click http://sbi-yono-update.top/login.php to update your PAN immediately to avoid permanent deactivation.'
      },
      parcel: {
        sender: '+919988776655',
        body: 'Sorry, we could not deliver your parcel today. As no one was at home, you must reschedule your delivery here: http://bit.ly/del-track-post'
      }
    };

    let activeFilter = 'All';
    let appState = null;
    let notifTimer = null;
    let islandTimer = null;

    // Web Audio Synthesizer for Native Haptic/Audio Cues
    let audioCtx = null;
    function playBeep(type) {
      try {
        if (!audioCtx) {
          const AudioContext = window.AudioContext || window.webkitAudioContext;
          if (AudioContext) audioCtx = new AudioContext();
        }
        if (!audioCtx) return;
        if (audioCtx.state === 'suspended') audioCtx.resume();

        const osc = audioCtx.createOscillator();
        const gain = audioCtx.createGain();
        osc.connect(gain);
        gain.connect(audioCtx.destination);

        const now = audioCtx.currentTime;
        if (type === 'safe') {
          osc.type = 'sine';
          osc.frequency.setValueAtTime(1318.51, now);
          osc.frequency.exponentialRampToValueAtTime(1760.00, now + 0.12);
          gain.gain.setValueAtTime(0.08, now);
          gain.gain.exponentialRampToValueAtTime(0.001, now + 0.25);
          osc.start(now);
          osc.stop(now + 0.25);
        } else {
          osc.type = 'sawtooth';
          osc.frequency.setValueAtTime(440, now);
          osc.frequency.setValueAtTime(311.13, now + 0.1);
          gain.gain.setValueAtTime(0.12, now);
          gain.gain.exponentialRampToValueAtTime(0.001, now + 0.35);
          osc.start(now);
          osc.stop(now + 0.35);
        }
      } catch (e) {
        // Audio optional
      }
    }

    // Dynamic Clock
    function updateClock() {
      const el = document.getElementById('phone-clock');
      if (el) {
        const d = new Date();
        el.innerText = d.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
      }
    }
    setInterval(updateClock, 1000);
    updateClock();

    // Fetch Full State
    async function fetchState() {
      try {
        const res = await fetch('/api/state');
        const data = await res.json();
        appState = data;
        renderAll(data);
      } catch (err) {
        console.error('Fetch state error:', err);
      }
    }

    // Render Everything
    function renderAll(data) {
      const isStudent = data.mode === 'student';
      
      // Personas
      document.getElementById('phone-persona-badge').innerText = isStudent ? '🎓 Student' : '💼 Adult';
      document.getElementById('dock-persona-student').classList.toggle('active', isStudent);
      document.getElementById('dock-persona-adult').classList.toggle('active', !isStudent);

      // Spend Card
      const total = Number(data.total_spend || 0);
      document.getElementById('total-spend-text').innerText = total.toLocaleString('en-IN', {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
      });

      const budget = Number(data.monthly_budget || 1);
      const pct = Math.min(100, Math.round((total / budget) * 100));
      const fill = document.getElementById('spend-progress-fill');
      fill.style.width = pct + '%';
      fill.style.backgroundColor = pct > 100 ? '#ef4444' : (pct > 80 ? '#f59e0b' : '#10b981');

      document.getElementById('budget-status-text').innerText = pct + '% of ₹' + budget.toLocaleString('en-IN');
      
      const rem = Math.max(0, budget - total);
      document.getElementById('budget-remaining-text').innerText = '₹' + rem.toLocaleString('en-IN') + ' left';

      // Threat Badge
      const threatCount = (data.quarantined || []).length;
      const badge = document.getElementById('nav-shield-badge');
      if (threatCount > 0) {
        badge.innerText = threatCount;
        badge.style.display = 'flex';
      } else {
        badge.style.display = 'none';
      }

      // Render Lists
      renderTxnList(data.transactions || []);
      renderThreatList(data.quarantined || []);
    }

    // Render Transactions
    function renderTxnList(txns) {
      const container = document.getElementById('txn-list-container');
      container.innerHTML = '';

      const filtered = activeFilter === 'All' ? txns : txns.filter(t => t.category === activeFilter);
      document.getElementById('txn-count-badge').innerText = filtered.length + ' items';

      if (filtered.length === 0) {
        container.innerHTML = '<div style="text-align:center; padding:30px 0; color:#64748b; font-size:12px;">No transactions found.</div>';
        return;
      }

      filtered.forEach(t => {
        const isCredit = t.type === 'CREDIT';
        let icon = '🛒';
        if (isCredit) icon = '💰';
        else if (t.category === 'Food & Dining') icon = '🍔';
        else if (t.category === 'Travel & Fuel') icon = '⛽';
        else if (t.category === 'Utilities') icon = '⚡';
        else if (t.category === 'Education') icon = '📚';

        const row = document.createElement('div');
        row.className = 'txn-card';
        row.innerHTML = `
          <div class="txn-left">
            <div class="txn-icon">${icon}</div>
            <div>
              <div class="txn-merchant">${escapeHtml(t.merchant)}</div>
              <div class="txn-meta">${escapeHtml(t.bank)} &bull; ${t.timestamp}</div>
            </div>
          </div>
          <div class="txn-right">
            <span class="txn-amt ${isCredit ? 'credit' : 'debit'}">
              ${isCredit ? '+' : '-'}₹${Number(t.amount).toLocaleString('en-IN', { minimumFractionDigits: 2 })}
            </span>
            <button class="del-btn" onclick="deleteTxn('${t.id}')" title="Delete">✕</button>
          </div>
        `;
        container.appendChild(row);
      });
    }

    // Render Quarantined Threats
    function renderThreatList(threats) {
      const container = document.getElementById('threat-list-container');
      container.innerHTML = '';
      document.getElementById('quarantine-count-badge').innerText = threats.length + ' Blocked';

      if (threats.length === 0) {
        container.innerHTML = `
          <div style="text-align:center; padding:40px 0; color:#64748b; font-size:12.5px;">
            <div style="font-size:26px; margin-bottom:6px;">✅</div>
            Zero threats detected.<br>Your inbox is secure.
          </div>
        `;
        return;
      }

      threats.forEach(q => {
        const card = document.createElement('div');
        card.className = 'threat-card';

        let secretSauceHtml = '';
        if (q.cross_validation && q.cross_validation.matched) {
          secretSauceHtml = `
            <div class="secret-sauce-alert">
              💡 <strong>Ledger Proof:</strong> ${escapeHtml(q.cross_validation.explanation)}<br>
              <span style="opacity:0.85;">Verified: ${escapeHtml(q.cross_validation.evidence)}</span>
            </div>
          `;
        }

        card.innerHTML = `
          <div class="threat-card-top">
            <span class="threat-sender">Sender: ${escapeHtml(q.sender)}</span>
            <div style="display:flex; align-items:center; gap:6px;">
              <span class="threat-score-pill">${Math.round(q.risk_score * 100)}% Threat</span>
              <button class="del-btn" onclick="deleteThreat('${q.id}')" title="Dismiss">✕</button>
            </div>
          </div>
          <div class="threat-body-quote">"${escapeHtml(q.body)}"</div>
          ${secretSauceHtml}
          <div style="font-size:10px; color:#94a3b8;">Notification suppressed &bull; Isolated on-device</div>
        `;
        container.appendChild(card);
      });
    }

    // Filter Category
    function filterCategory(cat) {
      activeFilter = cat;
      document.querySelectorAll('.chip').forEach(c => {
        const txt = c.innerText;
        const matches = (cat === 'All' && txt === 'All') ||
                        (cat === 'Food & Dining' && txt.includes('Food')) ||
                        (cat === 'Travel & Fuel' && txt.includes('Travel')) ||
                        (cat === 'Utilities' && txt.includes('Bills')) ||
                        (cat === 'Groceries' && txt.includes('Groceries')) ||
                        (cat === 'Education' && txt.includes('Study'));
        c.classList.toggle('active', matches);
      });
      if (appState) renderTxnList(appState.transactions || []);
    }

    // Switch Tabs inside Phone
    function switchPhoneTab(tab) {
      document.querySelectorAll('.tab-view').forEach(v => v.classList.remove('active'));
      document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));

      const target = document.getElementById('tab-' + tab);
      if (target) target.classList.add('active');

      const btn = document.getElementById('nav-' + tab);
      if (btn) btn.classList.add('active');
    }

    // Toggle Persona
    async function togglePersona() {
      const next = (appState && appState.mode === 'student') ? 'adult' : 'student';
      setPersona(next);
    }

    async function setPersona(mode) {
      try {
        await fetch('/api/set-mode', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ mode })
        });
        await fetchState();
      } catch (e) {
        console.error('Mode error:', e);
      }
    }

    // Trigger Presets
    function triggerPreset(key) {
      const p = PRESETS[key];
      if (!p) return;
      processSMS(p.sender, p.body);
    }

    // Send Custom
    function sendCustomSMS() {
      const sender = document.getElementById('custom-sender').value.trim();
      const body = document.getElementById('custom-text').value.trim();
      if (!body) return;
      processSMS(sender, body);
    }

    // Core Process SMS Flow
    async function processSMS(sender, body) {
      const statusEl = document.getElementById('live-telemetry-text');
      statusEl.innerText = 'Evaluating on-device...';

      try {
        const res = await fetch('/api/send-sms', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ sender, body })
        });
        const result = await res.json();

        // Update telemetry
        const isThreat = result.verdict === 'SMISHING_THREAT';
        statusEl.innerHTML = 'Speed: <strong>' + result.latency_ms + ' ms</strong> &bull; <span style="color:' + (isThreat ? '#f87171':'#34d399') + '">' + result.verdict + '</span>';

        // Trigger Audio Feedback
        playBeep(isThreat ? 'threat' : 'safe');

        // Dynamic Island Animation
        animateDynamicIsland(isThreat, isThreat ? '🛡️ Threat Quarantined' : '✓ Payment Recorded');

        // Dropdown Push Notification
        if (isThreat) {
          let desc = result.threat_indicators ? result.threat_indicators[0] : 'Malicious SMS blocked.';
          if (result.cross_validation && result.cross_validation.matched) {
            desc = 'Extortion scam! Your bill was already settled on Sep 12.';
          }
          showIOSNotification('🛡️ FinShield Defense', 'Malicious Phishing Blocked', desc, 'threat');
        } else {
          const amt = result.parsed_transaction ? ('₹' + result.parsed_transaction.amount) : 'Recorded';
          const cat = result.parsed_transaction ? result.parsed_transaction.category : 'General';
          showIOSNotification(sender, 'Payment Debited: ' + amt, 'Auto-categorized to ' + cat + ' in offline ledger.', 'safe');
          switchPhoneTab('expenses');
        }

        await fetchState();
      } catch (err) {
        statusEl.innerText = 'Error: ' + err.message;
      }
    }

    // Dynamic Island Expansion
    function animateDynamicIsland(isThreat, text) {
      const island = document.getElementById('dynamic-island');
      const content = document.getElementById('island-content');
      if (islandTimer) clearTimeout(islandTimer);

      island.className = 'dynamic-island ' + (isThreat ? 'expanded-threat' : 'expanded-safe');
      content.innerText = text;

      islandTimer = setTimeout(() => {
        island.className = 'dynamic-island';
        content.innerText = '';
      }, 3500);
    }

    // Push Notification Banner
    function showIOSNotification(app, title, body, type) {
      const notif = document.getElementById('ios-notification');
      if (notifTimer) clearTimeout(notifTimer);

      notif.className = 'ios-notification ' + type;
      document.getElementById('notif-app-name').innerText = app;
      document.getElementById('notif-title').innerText = title;
      document.getElementById('notif-body').innerText = body;

      notif.classList.remove('hidden');

      notifTimer = setTimeout(() => {
        notif.classList.add('hidden');
      }, 4200);
    }

    function handleNotificationClick() {
      const notif = document.getElementById('ios-notification');
      notif.classList.add('hidden');
      if (notif.classList.contains('threat')) {
        switchPhoneTab('shield');
      } else {
        switchPhoneTab('expenses');
      }
    }

    // Add Manual Expense Sheet
    function openAddSheet() {
      document.getElementById('add-sheet-backdrop').classList.add('active');
      document.getElementById('sheet-merchant').focus();
    }

    function closeAddSheet(e) {
      document.getElementById('add-sheet-backdrop').classList.remove('active');
    }

    async function submitManualExpense() {
      const merchant = document.getElementById('sheet-merchant').value.trim();
      const amount = parseFloat(document.getElementById('sheet-amount').value);
      const category = document.getElementById('sheet-category').value;

      if (!merchant || isNaN(amount) || amount <= 0) {
        alert('Please enter valid merchant and amount.');
        return;
      }

      try {
        await fetch('/api/add-manual-expense', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ merchant, amount, category })
        });
        closeAddSheet();
        document.getElementById('sheet-merchant').value = '';
        document.getElementById('sheet-amount').value = '';
        playBeep('safe');
        animateDynamicIsland(false, '✓ Added ₹' + amount);
        showIOSNotification('FinShield Manual', 'Cash Expense: ₹' + amount, 'Recorded ' + merchant + ' (' + category + ')', 'safe');
        await fetchState();
      } catch (err) {
        alert('Error adding expense: ' + err.message);
      }
    }

    // Deletes
    async function deleteTxn(id) {
      await fetch('/api/delete-transaction', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ id })
      });
      fetchState();
    }

    async function deleteThreat(id) {
      await fetch('/api/delete-quarantined', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ id })
      });
      fetchState();
    }

    // CSV & Reset
    function exportCSV() {
      window.location.href = '/api/export-csv';
    }

    async function resetAllData() {
      await fetch('/api/reset', { method: 'POST' });
      document.getElementById('live-telemetry-text').innerText = 'Data reset to defaults.';
      fetchState();
    }

    function escapeHtml(s) {
      if (!s) return '';
      return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
    }

    // Initial Load
    fetchState();
  </script>
</body>
</html>
"""

target_path = '/home/adil/final year project/project/web_app/public/index.html'
with open(target_path, 'w', encoding='utf-8') as f:
    f.write(html_code)

print('Written index.html successfully, size:', len(html_code))
