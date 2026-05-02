<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>Loan Recovery Diary</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI',Arial,sans-serif;background:#f0f2f5;min-height:100vh}
:root{
  --navy:#1F4E79;--teal:#117A65;--green:#1E8449;
  --red:#922B21;--amber:#B7770D;--purple:#7D3C98;
  --lbl:#D6E4F0;--inp:#EBF5FB;--border:#ccc
}

/* PIN SCREEN */
#pinScreen{position:fixed;inset:0;background:linear-gradient(135deg,#1F4E79,#2E75B6);display:flex;align-items:center;justify-content:center;z-index:1000}
.pin-card{background:#fff;border-radius:16px;padding:44px 40px;text-align:center;width:340px;box-shadow:0 16px 48px rgba(0,0,0,.25)}
.pin-icon{font-size:48px;margin-bottom:12px}
.pin-card h1{color:#1F4E79;font-size:20px;margin-bottom:4px}
.pin-card p{color:#888;font-size:13px;margin-bottom:24px}
.pin-inputs{display:flex;gap:12px;justify-content:center;margin-bottom:20px}
.pin-inputs input{width:52px;height:56px;border:2px solid #ddd;border-radius:8px;text-align:center;font-size:24px;font-weight:700;color:#1F4E79}
.pin-inputs input:focus{outline:none;border-color:#1F4E79}
.pin-btn{width:100%;background:#1F4E79;color:#fff;border:none;border-radius:8px;padding:13px;font-size:15px;font-weight:600;cursor:pointer}
.pin-btn:hover{background:#2E75B6}
.pin-error{color:#922B21;font-size:13px;margin-top:10px;display:none}
.pin-hint{color:#aaa;font-size:12px;margin-top:10px}

/* NAV */
nav{background:var(--navy);color:#fff;display:flex;align-items:center;padding:0 20px;height:54px;position:fixed;top:0;left:0;right:0;z-index:100;box-shadow:0 2px 8px rgba(0,0,0,.3)}
.brand{font-size:16px;font-weight:700;flex:1}
.brand span{color:#AED6F1}
.lock-btn{background:rgba(255,255,255,.15);border:1px solid rgba(255,255,255,.3);color:#fff;padding:5px 14px;border-radius:4px;cursor:pointer;font-size:13px}

/* SIDEBAR */
.sidebar{width:210px;background:#fff;position:fixed;top:54px;left:0;bottom:0;border-right:1px solid #ddd;overflow-y:auto;z-index:90}
.nav-item{display:flex;align-items:center;gap:10px;padding:11px 18px;cursor:pointer;font-size:13px;color:#444;border-left:3px solid transparent;transition:all .15s}
.nav-item:hover{background:#f5f5f5}
.nav-item.active{background:#EBF5FB;color:var(--navy);font-weight:600;border-left-color:var(--navy)}
.nav-icon{width:20px;text-align:center;font-size:15px}

/* MAIN */
.main{margin-left:210px;margin-top:54px;padding:20px;min-height:calc(100vh - 54px)}
.page{display:none}.page.active{display:block}

/* STAT CARDS */
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin-bottom:18px}
.stat{background:#fff;border-radius:8px;border:1px solid #e0e0e0;padding:16px;text-align:center}
.stat-n{font-size:26px;font-weight:700;color:var(--navy)}
.stat-l{font-size:12px;color:#777;margin-top:4px}

/* CARD */
.card{background:#fff;border-radius:8px;border:1px solid #e0e0e0;padding:20px;margin-bottom:16px}
.card-title{font-size:15px;font-weight:600;color:var(--navy);margin-bottom:14px;padding-bottom:8px;border-bottom:2px solid #EBF5FB}

/* FORM */
.fg{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.f{display:flex;flex-direction:column;gap:3px}
.f label{font-size:11px;font-weight:600;color:#555;text-transform:uppercase;letter-spacing:.3px}
.f input,.f select,.f textarea{border:1px solid var(--border);border-radius:4px;padding:7px 10px;font-size:13px;background:var(--inp);color:#0D47A1}
.f input:focus,.f select:focus,.f textarea:focus{outline:none;border-color:var(--navy);background:#fff}
.f.full{grid-column:1/-1}
.sh{grid-column:1/-1;padding:7px 10px;border-radius:4px;font-size:12px;font-weight:700;color:#fff;margin-top:6px;letter-spacing:.5px}
.sh.navy{background:var(--navy)}
.sh.teal{background:var(--teal)}
.sh.purple{background:var(--purple)}
.sh.amber{background:var(--amber)}
.sh.green{background:var(--green)}

/* BUTTONS */
.btn{padding:8px 16px;border:none;border-radius:4px;cursor:pointer;font-size:13px;font-weight:600;transition:opacity .15s}
.btn:hover{opacity:.85}
.bg{background:var(--green);color:#fff}
.br{background:var(--red);color:#fff}
.ba{background:var(--amber);color:#fff}
.bt{background:var(--teal);color:#fff}
.bn{background:var(--navy);color:#fff}
.bx{background:#666;color:#fff}
.btn-row{display:flex;gap:8px;margin-bottom:14px;flex-wrap:wrap}

/* INFO PANEL */
.irow{display:flex;flex-wrap:wrap}
.il{font-size:12px;font-weight:600;color:#555;background:var(--lbl);padding:6px 8px;border:1px solid #ccc;width:40%}
.iv{font-size:13px;color:#0D47A1;background:var(--inp);padding:6px 8px;border:1px solid #ccc;width:60%}
.ihdr{width:100%;padding:7px 10px;font-size:12px;font-weight:700;color:#fff;border-radius:3px;margin-top:8px;letter-spacing:.3px}
.ihdr.navy{background:var(--navy)}
.ihdr.teal{background:var(--teal)}
.ihdr.purple{background:var(--purple)}
.ihdr.amber{background:var(--amber)}
.ihdr.green{background:var(--green)}

/* TABLE */
.tw{overflow-x:auto;margin-top:4px}
table{width:100%;border-collapse:collapse;font-size:12px}
th{background:var(--navy);color:#fff;padding:8px 8px;text-align:left;white-space:nowrap;font-size:11px}
td{padding:7px 8px;border-bottom:1px solid #eee}
tr:hover td{background:#f0f5ff}
tr:nth-child(even) td{background:#fafafa}
.th-teal th{background:var(--teal)}
.th-green th{background:var(--green)}
.badge{padding:2px 7px;border-radius:10px;font-size:10px;font-weight:700}
.b-red{background:#FADBD8;color:var(--red)}
.b-green{background:#D5F5E3;color:var(--green)}
.b-amber{background:#FEF9E7;color:var(--amber)}

/* SEARCH */
.search-bar{display:flex;gap:10px;align-items:center;margin-bottom:14px}
.search-bar input{flex:1;border:2px solid var(--navy);border-radius:4px;padding:9px 12px;font-size:14px;font-weight:700;background:#FFF9C4;color:#7D4E00}
.search-bar input:focus{outline:none}

/* INFO BAR */
.info-bar{background:#AED6F1;padding:8px 14px;border-radius:4px;font-size:13px;font-weight:600;color:#1A252F;margin-bottom:14px}

/* TOAST */
.toast{position:fixed;bottom:24px;right:24px;padding:12px 20px;border-radius:6px;font-size:14px;font-weight:500;color:#fff;z-index:9999;animation:tin .3s;max-width:320px}
.t-ok{background:var(--green)}.t-err{background:var(--red)}
@keyframes tin{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}

/* CONFIRM MODAL */
.modal{display:none;position:fixed;inset:0;background:rgba(0,0,0,.5);z-index:500;align-items:center;justify-content:center}
.modal.open{display:flex}
.modal-box{background:#fff;border-radius:10px;padding:28px;max-width:400px;width:90%;text-align:center}
.modal-box h3{font-size:16px;font-weight:600;color:var(--red);margin-bottom:10px}
.modal-box p{font-size:13px;color:#444;margin-bottom:18px;line-height:1.6}
.modal-btns{display:flex;gap:10px;justify-content:center}

@media(max-width:700px){.sidebar{display:none}.main{margin-left:0}.fg{grid-template-columns:1fr}}
</style>
</head>
<body>

<!-- PIN SCREEN -->
<div id="pinScreen">
  <div class="pin-card">
    <div class="pin-icon">🔐</div>
    <h1>Loan Recovery Diary</h1>
    <p>Enter your 4-digit PIN to access</p>
    <div class="pin-inputs">
      <input type="password" maxlength="1" id="p1" oninput="pinNext(this,'p2')" onkeyup="checkPin()">
      <input type="password" maxlength="1" id="p2" oninput="pinNext(this,'p3')" onkeyup="checkPin()">
      <input type="password" maxlength="1" id="p3" oninput="pinNext(this,'p4')" onkeyup="checkPin()">
      <input type="password" maxlength="1" id="p4" onkeyup="checkPin()">
    </div>
    <button class="pin-btn" onclick="unlock()">Unlock</button>
    <div class="pin-error" id="pinErr">Wrong PIN. Try again.</div>
    <div class="pin-hint">Default PIN: 1234</div>
  </div>
</div>

<!-- NAV -->
<nav>
  <div class="brand">📋 Loan Recovery <span>Diary</span></div>
  <button class="lock-btn" onclick="lock()">🔒 Lock</button>
</nav>

<!-- SIDEBAR -->
<aside class="sidebar">
  <div class="nav-item active" data-page="dashboard" onclick="nav(this)"><span class="nav-icon">🏠</span>Dashboard</div>
  <div class="nav-item" data-page="entry" onclick="nav(this)"><span class="nav-icon">📝</span>Loan Data Entry</div>
  <div class="nav-item" data-page="action" onclick="nav(this)"><span class="nav-icon">💾</span>Recovery Action Entry</div>
  <div class="nav-item" data-page="search" onclick="nav(this)"><span class="nav-icon">🔍</span>Loan Search</div>
  <div class="nav-item" data-page="lstore" onclick="nav(this)"><span class="nav-icon">🗄️</span>Loan Data Store</div>
  <div class="nav-item" data-page="astore" onclick="nav(this)"><span class="nav-icon">📁</span>Recovery Action Store</div>
</aside>

<!-- MAIN CONTENT -->
<main class="main">

<!-- DASHBOARD -->
<div class="page active" id="page-dashboard">
  <div class="stats">
    <div class="stat"><div class="stat-n" id="s-loans">—</div><div class="stat-l">Total Loans</div></div>
    <div class="stat"><div class="stat-n" id="s-over" style="color:var(--red)">—</div><div class="stat-l">Overdue Loans</div></div>
    <div class="stat"><div class="stat-n" id="s-acts">—</div><div class="stat-l">Actions Logged</div></div>
    <div class="stat"><div class="stat-n" id="s-arr" style="font-size:18px;color:var(--red)">—</div><div class="stat-l">Total Arrears (Rs.)</div></div>
  </div>
  <div class="card">
    <div class="card-title">Quick Actions</div>
    <div class="btn-row">
      <button class="btn bg" onclick="goEntry()">➕ Add New Loan</button>
      <button class="btn bt" onclick="nav(document.querySelector('[data-page=action]'))">💾 Log Recovery Action</button>
      <button class="btn bn" onclick="nav(document.querySelector('[data-page=search]'))">🔍 Search Loan</button>
      <button class="btn ba" onclick="nav(document.querySelector('[data-page=lstore]'))">📋 All Loans</button>
    </div>
  </div>
  <div class="card">
    <div class="card-title">Recent Recovery Actions</div>
    <div class="tw"><table class="th-teal"><thead><tr><th>Loan No.</th><th>Action Taken</th><th>Action Date</th><th>Legal Stage</th><th>Saved At</th></tr></thead>
    <tbody id="d-recent"></tbody></table></div>
  </div>
</div>

<!-- LOAN DATA ENTRY -->
<div class="page" id="page-entry">
  <div class="card">
    <div class="card-title">Loan Data Entry</div>
    <div class="btn-row">
      <button class="btn bg" onclick="addLoan()">➕ ADD</button>
      <button class="btn br" onclick="confirmDelete()">🗑 DELETE</button>
      <button class="btn ba" onclick="updateLoan()">✏️ UPDATE</button>
      <button class="btn bx" onclick="clearForm()">✖ CLEAR</button>
    </div>
    <div class="info-bar">🔍 Type Loan No. below and press Tab or Enter — all details load automatically</div>
    <div class="fg">
      <div class="sh navy">① Loan Details</div>
      <div class="f"><label>Loan No. *</label><input id="e_loan_no" placeholder="Enter Loan No." onchange="autoLoad()"></div>
      <div class="f"><label>Loan Type</label><input id="e_loan_type"></div>
      <div class="f"><label>Granted Amount (Rs.)</label><input id="e_granted_amount" type="number" step="0.01"></div>
      <div class="f"><label>Date of Grant</label><input id="e_date_of_grant" type="date"></div>
      <div class="f"><label>Capital Outstanding (Rs.)</label><input id="e_capital_outstanding" type="number" step="0.01"></div>
      <div class="f"><label>Interest Rate (%)</label><input id="e_interest_rate" type="number" step="0.01"></div>
      <div class="f"><label>Monthly Installment (Rs.)</label><input id="e_monthly_installment" type="number" step="0.01"></div>
      <div class="f"><label>No. of Installments</label><input id="e_num_installments" type="number"></div>
      <div class="f"><label>Arrears Amount (Rs.)</label><input id="e_arrears" type="number" step="0.01"></div>
      <div class="f"><label>Loan Status</label><input id="e_loan_status"></div>

      <div class="sh teal">② Borrower Details</div>
      <div class="f"><label>Borrower Name *</label><input id="e_borrower_name"></div>
      <div class="f"><label>NIC / ID No.</label><input id="e_nic"></div>
      <div class="f"><label>Address Line 1</label><input id="e_address1"></div>
      <div class="f"><label>Address Line 2</label><input id="e_address2"></div>
      <div class="f"><label>City / Town</label><input id="e_city"></div>
      <div class="f"><label>District</label><input id="e_district"></div>
      <div class="f"><label>Mobile No.</label><input id="e_mobile"></div>
      <div class="f"><label>Home Phone</label><input id="e_home_phone"></div>
      <div class="f"><label>Email</label><input id="e_email" type="email"></div>
      <div class="f"><label>Occupation</label><input id="e_occupation"></div>

      <div class="sh purple">③ Co-Borrower Details</div>
      <div class="f"><label>Co-Borrower Name</label><input id="e_cob_name"></div>
      <div class="f"><label>Relationship</label><input id="e_cob_relationship"></div>
      <div class="f"><label>Address Line 1</label><input id="e_cob_address1"></div>
      <div class="f"><label>Address Line 2</label><input id="e_cob_address2"></div>
      <div class="f"><label>City / Town</label><input id="e_cob_city"></div>
      <div class="f"><label>District</label><input id="e_cob_district"></div>
      <div class="f"><label>Mobile No.</label><input id="e_cob_mobile"></div>
      <div class="f"><label>Home Phone</label><input id="e_cob_home"></div>
      <div class="f"><label>NIC / ID No.</label><input id="e_cob_nic"></div>
      <div class="f"><label>Occupation</label><input id="e_cob_occupation"></div>

      <div class="sh amber">④ Type of Security</div>
      <div class="f"><label>Security Type *</label>
        <select id="e_security_type">
          <option value="">-- Select --</option>
          <option>01.Personal Guarantor</option>
          <option>02.Immovable Property</option>
          <option>03.Movable Property</option>
          <option>04.Loan Agreement</option>
          <option>05.Other Security</option>
        </select>
      </div>
      <div class="f"><label>Security Description</label><input id="e_security_desc"></div>

      <div class="sh green">⑤ Guarantor 1</div>
      <div class="f"><label>Name</label><input id="e_g1_name"></div>
      <div class="f"><label>Relationship</label><input id="e_g1_relationship"></div>
      <div class="f"><label>Address Line 1</label><input id="e_g1_address1"></div>
      <div class="f"><label>Address Line 2</label><input id="e_g1_address2"></div>
      <div class="f"><label>City</label><input id="e_g1_city"></div>
      <div class="f"><label>District</label><input id="e_g1_district"></div>
      <div class="f"><label>Mobile</label><input id="e_g1_mobile"></div>
      <div class="f"><label>Home Phone</label><input id="e_g1_home"></div>
      <div class="f"><label>NIC</label><input id="e_g1_nic"></div>
      <div class="f"><label>Occupation</label><input id="e_g1_occupation"></div>

      <div class="sh green">⑥ Guarantor 2</div>
      <div class="f"><label>Name</label><input id="e_g2_name"></div>
      <div class="f"><label>Relationship</label><input id="e_g2_relationship"></div>
      <div class="f"><label>Address Line 1</label><input id="e_g2_address1"></div>
      <div class="f"><label>Address Line 2</label><input id="e_g2_address2"></div>
      <div class="f"><label>City</label><input id="e_g2_city"></div>
      <div class="f"><label>District</label><input id="e_g2_district"></div>
      <div class="f"><label>Mobile</label><input id="e_g2_mobile"></div>
      <div class="f"><label>Home Phone</label><input id="e_g2_home"></div>
      <div class="f"><label>NIC</label><input id="e_g2_nic"></div>
      <div class="f"><label>Occupation</label><input id="e_g2_occupation"></div>
    </div>
  </div>
</div>

<!-- RECOVERY ACTION ENTRY -->
<div class="page" id="page-action">
  <div class="card">
    <div class="card-title">Recovery Action Entry</div>
    <div class="info-bar">🔍 Type Loan No. and press Tab — borrower details auto-fill</div>
    <div class="fg">
      <div class="sh navy">① Loan Identification</div>
      <div class="f"><label>Loan No. *</label><input id="a_loan_no" onchange="autoLoadAction()"></div>
      <div class="f"><label>Borrower Name (auto)</label><input id="a_name" readonly style="background:#E8F4F8;color:#1A3A5C"></div>
      <div class="f"><label>Capital Outstanding (auto)</label><input id="a_cap" readonly style="background:#E8F4F8;color:#1A3A5C"></div>
      <div class="f"><label>Arrears Amount (auto)</label><input id="a_arr" readonly style="background:#E8F4F8;color:#1A3A5C"></div>
      <div class="sh teal">② Recovery Action Details</div>
      <div class="f"><label>Last Payment Date</label><input id="a_lpd" type="date"></div>
      <div class="f"><label>Last Payment Amount (Rs.)</label><input id="a_lpa" type="number" step="0.01"></div>
      <div class="f"><label>Action Taken *</label><input id="a_action" placeholder="e.g. Phone call, Letter sent"></div>
      <div class="f"><label>Action Date *</label><input id="a_adate" type="date"></div>
      <div class="f"><label>Next Action</label><input id="a_next"></div>
      <div class="f"><label>Next Action Date</label><input id="a_ndate" type="date"></div>
      <div class="f"><label>Legal Stage</label><input id="a_legal"></div>
      <div class="f full"><label>Remarks / Notes</label><textarea id="a_remarks" rows="3"></textarea></div>
    </div>
    <button class="btn bt" style="width:100%;padding:12px;font-size:15px;margin-top:12px" onclick="saveAction()">💾  SAVE RECOVERY ACTION</button>
  </div>
  <div class="card">
    <div class="card-title" style="color:var(--teal)">③ Recent Action History for this Loan</div>
    <div class="tw"><table class="th-teal"><thead><tr><th>Date & Time</th><th>Action Taken</th><th>Action Date</th><th>Next Action</th><th>Next Date</th><th>Legal Stage</th></tr></thead>
    <tbody id="a-hist"></tbody></table></div>
  </div>
</div>

<!-- LOAN SEARCH -->
<div class="page" id="page-search">
  <div class="card">
    <div class="search-bar">
      <span style="font-weight:700;color:var(--navy);font-size:14px;white-space:nowrap">🔍 Loan Number :</span>
      <input id="srch" placeholder="Type loan number then press Enter" onkeyup="if(event.key==='Enter')doSearch()">
      <button class="btn bn" onclick="doSearch()">Search</button>
    </div>
    <div id="sr-results" style="display:none">
      <div class="ihdr navy">A · Borrower Details</div>
      <div class="irow">
        <div class="il">Borrower Name</div><div class="iv" id="r_name"></div>
        <div class="il">NIC / ID No.</div><div class="iv" id="r_nic"></div>
        <div class="il">Address Line 1</div><div class="iv" id="r_addr1"></div>
        <div class="il">Address Line 2</div><div class="iv" id="r_addr2"></div>
        <div class="il">City / Town</div><div class="iv" id="r_city"></div>
        <div class="il">District</div><div class="iv" id="r_dist"></div>
        <div class="il">Mobile No.</div><div class="iv" id="r_mob"></div>
        <div class="il">Home Phone</div><div class="iv" id="r_home"></div>
      </div>
      <div class="ihdr purple">B · Co-Borrower Details</div>
      <div class="irow">
        <div class="il">Co-Borrower Name</div><div class="iv" id="r_cob_name"></div>
        <div class="il">Relationship</div><div class="iv" id="r_cob_rel"></div>
        <div class="il">Mobile No.</div><div class="iv" id="r_cob_mob"></div>
        <div class="il">Home Phone</div><div class="iv" id="r_cob_home"></div>
      </div>
      <div class="ihdr amber">C · Type of Security</div>
      <div class="irow">
        <div class="il">Security Type</div><div class="iv" id="r_sec_type"></div>
        <div class="il">Description</div><div class="iv" id="r_sec_desc"></div>
      </div>
      <div class="ihdr navy">D · Financial Summary</div>
      <div class="irow">
        <div class="il">Granted Amount</div><div class="iv" id="r_granted"></div>
        <div class="il">Capital Outstanding</div><div class="iv" id="r_cap"></div>
        <div class="il">Arrears Amount</div><div class="iv" id="r_arr"></div>
        <div class="il">Loan Status</div><div class="iv" id="r_status"></div>
      </div>
      <div class="ihdr amber">E · Latest Recorded Action</div>
      <div class="irow">
        <div class="il">Last Payment Date</div><div class="iv" id="r_lpd"></div>
        <div class="il">Last Payment (Rs.)</div><div class="iv" id="r_lpa"></div>
        <div class="il">Action Taken</div><div class="iv" id="r_act"></div>
        <div class="il">Action Date</div><div class="iv" id="r_adate"></div>
        <div class="il">Next Action</div><div class="iv" id="r_next"></div>
        <div class="il">Next Action Date</div><div class="iv" id="r_ndate"></div>
        <div class="il" style="width:30%">Legal Stage</div><div class="iv" style="width:70%" id="r_legal"></div>
      </div>
      <div class="ihdr green">F · Recovery Action History (all saved actions)</div>
      <div class="tw"><table class="th-green" style="margin-top:6px"><thead><tr><th>Date & Time</th><th>Action Taken</th><th>Action Date</th><th>Next Action</th><th>Next Date</th><th>Legal Stage</th><th>Last Pay Date</th><th>Last Pay (Rs.)</th><th>Remarks</th></tr></thead>
      <tbody id="r_hist"></tbody></table></div>
    </div>
    <div id="sr-none" style="display:none;text-align:center;padding:30px;color:#888">Loan not found. Check the loan number and try again.</div>
  </div>
</div>

<!-- LOAN DATA STORE -->
<div class="page" id="page-lstore">
  <div class="card">
    <div class="card-title">Loan Data Store <span id="l-count" style="font-size:13px;font-weight:400;color:#888"></span></div>
    <div class="btn-row">
      <input placeholder="Filter by loan no. or name..." style="padding:7px 10px;border:1px solid #ccc;border-radius:4px;font-size:13px;width:250px" id="l-filter" oninput="filterLoans()">
      <button class="btn bn" onclick="loadLStore()">↻ Refresh</button>
    </div>
    <div class="tw"><table><thead><tr><th>Loan No.</th><th>Borrower Name</th><th>Granted (Rs.)</th><th>Capital Out. (Rs.)</th><th>Arrears (Rs.)</th><th>Status</th><th>Security Type</th><th>Date of Grant</th><th>Edit</th></tr></thead>
    <tbody id="l-body"></tbody></table></div>
  </div>
</div>

<!-- RECOVERY ACTION STORE -->
<div class="page" id="page-astore">
  <div class="card">
    <div class="card-title">Recovery Action Store <span id="a-count" style="font-size:13px;font-weight:400;color:#888"></span></div>
    <div class="btn-row">
      <input placeholder="Filter by loan no. or action..." style="padding:7px 10px;border:1px solid #ccc;border-radius:4px;font-size:13px;width:250px" id="a-filter" oninput="filterActions()">
      <button class="btn bn" onclick="loadAStore()">↻ Refresh</button>
    </div>
    <div class="tw"><table><thead><tr><th>Loan No.</th><th>Date & Time</th><th>Action Taken</th><th>Action Date</th><th>Next Action</th><th>Next Date</th><th>Legal Stage</th><th>Last Pay Date</th><th>Last Pay (Rs.)</th><th>Remarks</th></tr></thead>
    <tbody id="a-body"></tbody></table></div>
  </div>
</div>

</main>

<!-- DELETE CONFIRM MODAL -->
<div class="modal" id="delModal">
  <div class="modal-box">
    <h3>⚠️ Permanent Delete</h3>
    <p id="delMsg">Are you sure you want to permanently delete this loan record and ALL its recovery actions?<br><br>This action CANNOT be undone.</p>
    <div class="modal-btns">
      <button class="btn bx" onclick="closeModal()">Cancel</button>
      <button class="btn br" onclick="doDelete()">Yes, Delete Permanently</button>
    </div>
  </div>
</div>

<script>
const $ = id => document.getElementById(id);
let allLoans=[], allActs=[];

// ── PIN ──────────────────────────────────────────────────────────
function pinNext(el, nextId){
  if(el.value) $(nextId)&&$(nextId).focus();
}
function checkPin(){
  const p=['p1','p2','p3','p4'].map(id=>$(id).value).join('');
  if(p.length===4) unlock();
}
async function unlock(){
  const pin=['p1','p2','p3','p4'].map(id=>$(id).value).join('');
  const r=await api('/api/unlock','POST',{pin});
  if(r.success){$('pinScreen').style.display='none';init();}
  else{$('pinErr').style.display='block';['p1','p2','p3','p4'].forEach(id=>$(id).value='');$('p1').focus();}
}
async function lock(){
  await api('/api/lock','POST');
  $('pinScreen').style.display='flex';
  ['p1','p2','p3','p4'].forEach(id=>$(id).value='');
  $('p1').focus();
}
async function checkStatus(){
  const s=await api('/api/status');
  if(s.unlocked){$('pinScreen').style.display='none';init();}
  else{$('p1').focus();}
}

// ── CORE ─────────────────────────────────────────────────────────
async function api(url,method='GET',body=null){
  const o={method,headers:{'Content-Type':'application/json'},credentials:'include'};
  if(body) o.body=JSON.stringify(body);
  const r=await fetch(url,o);
  return r.json();
}
function fmt(n){
  if(n===null||n===undefined||n==='') return '—';
  return Number(n).toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2});
}
function toast(msg,type='ok'){
  const t=document.createElement('div');
  t.className='toast t-'+type; t.textContent=msg;
  document.body.appendChild(t);
  setTimeout(()=>t.remove(),3500);
}
function nav(el){
  document.querySelectorAll('.nav-item').forEach(x=>x.classList.remove('active'));
  document.querySelectorAll('.page').forEach(x=>x.classList.remove('active'));
  el.classList.add('active');
  $('page-'+el.dataset.page).classList.add('active');
  const p=el.dataset.page;
  if(p==='dashboard'){loadStats();loadRecent();}
  if(p==='lstore') loadLStore();
  if(p==='astore') loadAStore();
}

// ── INIT ─────────────────────────────────────────────────────────
async function init(){loadStats();loadRecent();}
async function loadStats(){
  const s=await api('/api/stats');
  $('s-loans').textContent=s.total_loans;
  $('s-over').textContent=s.overdue;
  $('s-acts').textContent=s.total_actions;
  $('s-arr').textContent='Rs. '+fmt(s.total_arrears);
}
async function loadRecent(){
  const a=await api('/api/actions');
  $('d-recent').innerHTML=a.length?a.slice(0,8).map(x=>`<tr>
    <td><b>${x.loan_no}</b></td><td>${x.action_taken||''}</td>
    <td>${x.action_date||''}</td><td>${x.legal_stage||''}</td><td>${x.saved_at||''}</td>
  </tr>`).join(''):'<tr><td colspan="5" style="text-align:center;color:#888;padding:14px">No actions logged yet</td></tr>';
}

// ── LOAN ENTRY ───────────────────────────────────────────────────
const EF=['loan_no','loan_type','granted_amount','date_of_grant','capital_outstanding','interest_rate','monthly_installment','num_installments','arrears','loan_status','borrower_name','nic','address1','address2','city','district','mobile','home_phone','email','occupation','cob_name','cob_relationship','cob_address1','cob_address2','cob_city','cob_district','cob_mobile','cob_home','cob_nic','cob_occupation','security_type','security_desc','g1_name','g1_relationship','g1_address1','g1_address2','g1_city','g1_district','g1_mobile','g1_home','g1_nic','g1_occupation','g2_name','g2_relationship','g2_address1','g2_address2','g2_city','g2_district','g2_mobile','g2_home','g2_nic','g2_occupation'];

function getForm(){const d={};EF.forEach(f=>{const e=$('e_'+f);if(e)d[f]=e.value||null;});return d;}
function fillForm(l){EF.forEach(f=>{const e=$('e_'+f);if(e)e.value=l[f]||'';});}
function clearForm(){EF.forEach(f=>{const e=$('e_'+f);if(e)e.value='';});$('e_loan_no').focus();}
function goEntry(){nav(document.querySelector('[data-page=entry]'));clearForm();}

async function autoLoad(){
  const ln=$('e_loan_no').value.trim();
  if(!ln) return;
  const l=await api('/api/loans/'+ln);
  if(!l.error) fillForm(l);
}
async function addLoan(){
  const d=getForm();
  if(!d.loan_no){toast('Please enter a Loan Number','err');return;}
  if(!d.borrower_name){toast('Borrower Name is required','err');return;}
  const r=await api('/api/loans','POST',d);
  if(r.error) toast(r.error,'err');
  else{toast('Loan No. '+d.loan_no+' saved!','ok');loadStats();}
}
async function updateLoan(){
  const d=getForm();
  if(!d.loan_no){toast('Please enter a Loan Number','err');return;}
  if(!confirm('Update Loan No. '+d.loan_no+'?\nThe record will be overwritten.')) return;
  const r=await api('/api/loans/'+d.loan_no,'PUT',d);
  if(r.error) toast(r.error,'err');
  else toast('Loan No. '+d.loan_no+' updated!','ok');
}
function confirmDelete(){
  const ln=$('e_loan_no').value.trim();
  if(!ln){toast('Please enter a Loan Number','err');return;}
  $('delMsg').innerHTML='You are about to <b>permanently delete</b> all data for:<br><br><b>Loan No.: '+ln+'</b><br><br>This will also delete ALL recovery actions for this loan.<br>This action CANNOT be undone.';
  $('delModal').classList.add('open');
}
function closeModal(){$('delModal').classList.remove('open');}
async function doDelete(){
  const ln=$('e_loan_no').value.trim();
  closeModal();
  const r=await api('/api/loans/'+ln,'DELETE');
  if(r.error) toast(r.error,'err');
  else{toast('Loan No. '+ln+' permanently deleted.','ok');clearForm();loadStats();}
}

// ── ACTION ENTRY ─────────────────────────────────────────────────
async function autoLoadAction(){
  const ln=$('a_loan_no').value.trim();
  if(!ln) return;
  const l=await api('/api/loans/'+ln);
  if(l.error){toast('Loan '+ln+' not found. Add it in Loan Data Entry first.','err');return;}
  $('a_name').value=l.borrower_name||'';
  $('a_cap').value=l.capital_outstanding||'';
  $('a_arr').value=l.arrears||'';
  loadAHist(ln);
}
async function loadAHist(ln){
  const a=await api('/api/actions/'+ln);
  $('a-hist').innerHTML=a.length?a.map(x=>`<tr>
    <td>${x.saved_at}</td><td>${x.action_taken||''}</td><td>${x.action_date||''}</td>
    <td>${x.next_action||''}</td><td>${x.next_action_date||''}</td><td>${x.legal_stage||''}</td>
  </tr>`).join(''):'<tr><td colspan="6" style="text-align:center;color:#888;padding:12px">No actions yet for this loan</td></tr>';
}
async function saveAction(){
  const ln=$('a_loan_no').value.trim();
  const act=$('a_action').value.trim();
  if(!ln){toast('Please enter a Loan Number','err');return;}
  if(!act){toast('Action Taken is required','err');return;}
  const data={loan_no:ln,action_taken:act,action_date:$('a_adate').value,next_action:$('a_next').value,next_action_date:$('a_ndate').value,legal_stage:$('a_legal').value,last_pay_date:$('a_lpd').value,last_pay_amount:$('a_lpa').value||null,remarks:$('a_remarks').value};
  const r=await api('/api/actions','POST',data);
  if(r.error){toast(r.error,'err');return;}
  toast('Recovery action saved for Loan No. '+ln,'ok');
  ['a_action','a_adate','a_next','a_ndate','a_legal','a_lpd','a_lpa','a_remarks'].forEach(id=>$(id).value='');
  loadAHist(ln);loadStats();
}

// ── SEARCH ───────────────────────────────────────────────────────
async function doSearch(){
  const ln=$('srch').value.trim();
  if(!ln) return;
  $('sr-results').style.display='none';$('sr-none').style.display='none';
  const l=await api('/api/loans/'+ln);
  if(l.error){$('sr-none').style.display='block';return;}
  const s=(id,v)=>{const e=$(id);if(e)e.textContent=v||'—';};
  s('r_name',l.borrower_name);s('r_nic',l.nic);s('r_addr1',l.address1);s('r_addr2',l.address2);
  s('r_city',l.city);s('r_dist',l.district);s('r_mob',l.mobile);s('r_home',l.home_phone);
  s('r_cob_name',l.cob_name);s('r_cob_rel',l.cob_relationship);s('r_cob_mob',l.cob_mobile);s('r_cob_home',l.cob_home);
  s('r_sec_type',l.security_type);s('r_sec_desc',l.security_desc);
  s('r_granted','Rs. '+fmt(l.granted_amount));s('r_cap','Rs. '+fmt(l.capital_outstanding));
  s('r_arr','Rs. '+fmt(l.arrears));s('r_status',l.loan_status);
  const acts=await api('/api/actions/'+ln);
  if(acts.length){
    const a=acts[0];
    s('r_lpd',a.last_pay_date);s('r_lpa',a.last_pay_amount?'Rs. '+fmt(a.last_pay_amount):'—');
    s('r_act',a.action_taken);s('r_adate',a.action_date);
    s('r_next',a.next_action);s('r_ndate',a.next_action_date);s('r_legal',a.legal_stage);
  } else ['r_lpd','r_lpa','r_act','r_adate','r_next','r_ndate','r_legal'].forEach(id=>s(id,'—'));
  $('r_hist').innerHTML=acts.length?acts.map(a=>`<tr>
    <td>${a.saved_at}</td><td>${a.action_taken||''}</td><td>${a.action_date||''}</td>
    <td>${a.next_action||''}</td><td>${a.next_action_date||''}</td><td>${a.legal_stage||''}</td>
    <td>${a.last_pay_date||''}</td><td>${a.last_pay_amount?'Rs. '+fmt(a.last_pay_amount):''}</td>
    <td>${a.remarks||''}</td>
  </tr>`).join(''):'<tr><td colspan="9" style="text-align:center;color:#888;padding:12px">No recovery actions logged yet</td></tr>';
  $('sr-results').style.display='block';
}

// ── LOAN STORE ───────────────────────────────────────────────────
async function loadLStore(){
  allLoans=await api('/api/loans');
  $('l-count').textContent='('+allLoans.length+' records)';
  renderL(allLoans);
}
function renderL(loans){
  $('l-body').innerHTML=loans.length?loans.map(l=>`<tr>
    <td><b>${l.loan_no}</b></td><td>${l.borrower_name||''}</td>
    <td style="text-align:right">${fmt(l.granted_amount)}</td>
    <td style="text-align:right">${fmt(l.capital_outstanding)}</td>
    <td style="text-align:right;color:var(--red);font-weight:700">${fmt(l.arrears)}</td>
    <td><span class="badge ${l.loan_status&&l.loan_status.toLowerCase().includes('over')?'b-red':'b-green'}">${l.loan_status||''}</span></td>
    <td>${l.security_type||''}</td><td>${l.date_of_grant||''}</td>
    <td><button class="btn bn" style="padding:4px 10px;font-size:11px" onclick="editL('${l.loan_no}')">Edit</button></td>
  </tr>`).join(''):'<tr><td colspan="9" style="text-align:center;color:#888;padding:20px">No records yet</td></tr>';
}
function filterLoans(){const q=$('l-filter').value.toLowerCase();renderL(allLoans.filter(l=>(l.loan_no||'').toLowerCase().includes(q)||(l.borrower_name||'').toLowerCase().includes(q)));}
function editL(ln){nav(document.querySelector('[data-page=entry]'));$('e_loan_no').value=ln;autoLoad();}

// ── ACTION STORE ─────────────────────────────────────────────────
async function loadAStore(){
  allActs=await api('/api/actions');
  $('a-count').textContent='('+allActs.length+' entries)';
  renderA(allActs);
}
function renderA(acts){
  $('a-body').innerHTML=acts.length?acts.map(a=>`<tr>
    <td><b>${a.loan_no}</b></td><td>${a.saved_at}</td><td>${a.action_taken||''}</td>
    <td>${a.action_date||''}</td><td>${a.next_action||''}</td><td>${a.next_action_date||''}</td>
    <td>${a.legal_stage||''}</td><td>${a.last_pay_date||''}</td>
    <td>${a.last_pay_amount?'Rs. '+fmt(a.last_pay_amount):''}</td><td>${a.remarks||''}</td>
  </tr>`).join(''):'<tr><td colspan="10" style="text-align:center;color:#888;padding:20px">No actions logged yet</td></tr>';
}
function filterActions(){const q=$('a-filter').value.toLowerCase();renderA(allActs.filter(a=>(a.loan_no||'').toLowerCase().includes(q)||(a.action_taken||'').toLowerCase().includes(q)));}

checkStatus();
</script>
</body>
</html>
