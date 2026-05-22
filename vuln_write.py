f = open('/root/ZorvynLab/templates/modules/web_scanner.html', 'w')
f.write("""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{background:#0a0a0a;color:#00ff41;font-family:'Courier New',monospace;padding:20px}
h2{color:#00ff41;text-shadow:0 0 8px #00ff41;margin-bottom:5px}
.sub{color:#444;font-size:11px;margin-bottom:20px}
.box{background:#0d0d0d;border:1px solid #1a1a1a;padding:20px;border-radius:4px;margin-bottom:15px}
.lbl{font-size:11px;color:#888;display:block;margin-bottom:8px;letter-spacing:1px}
input{color:#00ff41;background:#111;border:1px solid #222;padding:10px;width:100%;margin-bottom:12px;font-family:'Courier New',monospace;font-size:12px;border-radius:4px}
.btn{background:transparent;border:1px solid #00ff41;color:#00ff41;padding:10px 25px;font-family:'Courier New',monospace;cursor:pointer;letter-spacing:1px;font-size:13px;margin-right:10px;margin-bottom:8px}
.btn:hover{background:#00ff41;color:#000}
.btn2{border-color:#ff4444;color:#ff4444}
.btn2:hover{background:#ff4444;color:#000}
.output{background:#050505;border:1px solid #1a1a1a;padding:20px;margin-top:15px;white-space:pre-wrap;font-size:13px;line-height:1.8;border-radius:4px;min-height:200px}
.stats{display:flex;gap:12px;flex-wrap:wrap;margin-bottom:15px}
.card{background:#0d0d0d;border:1px solid #1a1a1a;padding:12px 18px;flex:1;min-width:100px;text-align:center;border-radius:4px}
.num{font-size:1.8rem;font-weight:bold}
.lbl2{font-size:10px;color:#444;letter-spacing:1px;margin-top:4px}
.progress{width:100%;background:#111;border-radius:4px;height:6px;margin-bottom:16px;display:none}
.progress-bar{height:6px;background:#00ff41;border-radius:4px;width:0%;transition:width 0.3s}
</style>
</head>
<body>
<h2>>> MODULE 10 // VULNERABILITY SCANNER</h2>
<p class="sub">// Web Application Vulnerability Assessment Tool — Zorvyn Lab</p>

<div class="stats">
<div class="card"><div class="num" style="color:#ff4444" id="v-critical">0</div><div class="lbl2">CRITICAL</div></div>
<div class="card"><div class="num" style="color:#ffaa00" id="v-high">0</div><div class="lbl2">HIGH</div></div>
<div class="card"><div class="num" style="color:#00aaff" id="v-medium">0</div><div class="lbl2">MEDIUM</div></div>
<div class="card"><div class="num" style="color:#00ff41" id="v-low">0</div><div class="lbl2">LOW</div></div>
<div class="card"><div class="num" style="color:#00ff41" id="v-total">0</div><div class="lbl2">TOTAL CHECKS</div></div>
</div>

<div class="box">
<span class="lbl">// TARGET URL</span>
<input id="v-url" placeholder="https://example.com or http://192.168.1.1" />
<button class="btn" id="v-scan-btn">[ START VULN SCAN ]</button>
<button class="btn btn2" id="v-clear-btn">[ CLEAR ]</button>
</div>

<div class="progress" id="v-progress">
<div class="progress-bar" id="v-bar"></div>
</div>

<div class="output" id="v-out">// Vulnerability Scanner ready.\\n// Enter target URL and click START VULN SCAN.</div>

<script>
var checks = [
{id:'V-001',name:'SQL Injection Test',sev:'CRITICAL',col:'#ff4444',payload:'?id=1 OR 1=1--'},
{id:'V-002',name:'XSS Reflected Test',sev:'HIGH',col:'#ff6666',payload:'?q=<script>alert(1)</script>'},
{id:'V-003',name:'Path Traversal Test',sev:'CRITICAL',col:'#ff4444',payload:'/../../../etc/passwd'},
{id:'V-004',name:'Admin Panel Exposure',sev:'HIGH',col:'#ffaa00',payload:'/admin'},
{id:'V-005',name:'PHPMyAdmin Exposure',sev:'HIGH',col:'#ffaa00',payload:'/phpmyadmin'},
{id:'V-006',name:'Sensitive File .env',sev:'CRITICAL',col:'#ff4444',payload:'/.env'},
{id:'V-007',name:'Backup File Exposure',sev:'HIGH',col:'#ffaa00',payload:'/backup.sql'},
{id:'V-008',name:'Config File Exposure',sev:'HIGH',col:'#ffaa00',payload:'/config.php'},
{id:'V-009',name:'WordPress Login',sev:'MEDIUM',col:'#00aaff',payload:'/wp-login.php'},
{id:'V-010',name:'Directory Listing',sev:'MEDIUM',col:'#00aaff',payload:'/uploads/'},
{id:'V-011',name:'Git Exposure',sev:'CRITICAL',col:'#ff4444',payload:'/.git/config'},
{id:'V-012',name:'SSH Default Port',sev:'MEDIUM',col:'#00aaff',payload:':22'},
{id:'V-013',name:'FTP Anonymous',sev:'HIGH',col:'#ffaa00',payload:':21'},
{id:'V-014',name:'Robots.txt Disclosure',sev:'LOW',col:'#00ff41',payload:'/robots.txt'},
{id:'V-015',name:'Server Header Leak',sev:'LOW',col:'#00ff41',payload:'/'}
];

document.getElementById('v-clear-btn').onclick = function() {
    document.getElementById('v-url').value = '';
    document.getElementById('v-out').textContent = '// Cleared. Enter target URL.';
    ['v-critical','v-high','v-medium','v-low','v-total'].forEach(function(id) {
        document.getElementById(id).textContent = '0';
    });
    document.getElementById('v-progress').style.display = 'none';
    document.getElementById('v-bar').style.width = '0%';
};

document.getElementById('v-scan-btn').onclick = function() {
    var url = document.getElementById('v-url').value.trim();
    var out = document.getElementById('v-out');
    if (!url) { out.textContent = '// ERROR: Enter target URL'; return; }
    if (!url.startsWith('http')) { url = 'http://' + url; }

    var btn = document.getElementById('v-scan-btn');
    btn.disabled = true;
    btn.textContent = '[ SCANNING... ]';

    var progress = document.getElementById('v-progress');
    var bar = document.getElementById('v-bar');
    progress.style.display = 'block';

    var crit=0, high=0, med=0, low=0, res='';
    out.innerHTML = '<span style="color:#00aaff">// Initializing scan on: ' + url + '</span>\\n';
    out.innerHTML += '<span style="color:#00aaff">// Running ' + checks.length + ' vulnerability checks...</span>\\n';
    out.innerHTML += '<span style="color:#00ff41">============================================</span>\\n';

    var i = 0;
    function runCheck() {
        if (i >= checks.length) {
            var tc = crit + high + med + low;
            document.getElementById('v-critical').textContent = crit;
            document.getElementById('v-high').textContent = high;
            document.getElementById('v-medium').textContent = med;
            document.getElementById('v-low').textContent = low;
            document.getElementById('v-total').textContent = checks.length;
            out.innerHTML += '\\n<span style="color:#00ff41">============================================</span>\\n';
            out.innerHTML += '<span style="color:#00aaff">// SCAN COMPLETE</span>\\n';
            out.innerHTML += 'Total Checks : ' + checks.length + '\\n';
            out.innerHTML += 'Vulnerabilities: ' + tc + '\\n';
            out.innerHTML += '<span style="color:#00ff41">============================================</span>\\n';
            out.innerHTML += res;
            if (tc > 0) {
                out.innerHTML += '\\n<span style="color:#ffaa00">[!] Patch critical vulnerabilities immediately</span>\\n';
                out.innerHTML += '<span style="color:#ffaa00">[!] Enable WAF and input validation</span>\\n';
                out.innerHTML += '<span style="color:#ffaa00">[!] Restrict sensitive file access</span>\\n';
            } else {
                out.innerHTML += '\\n<span style="color:#00ff41">// No vulnerabilities detected. Good job!</span>\\n';
            }
            btn.disabled = false;
            btn.textContent = '[ START VULN SCAN ]';
            bar.style.width = '100%';
            return;
        }
        var check = checks[i];
        var pct = Math.round(((i+1)/checks.length)*100);
        bar.style.width = pct + '%';
        fetch('/api/vuln-check', {
            method: 'POST',
            headers: {'Content-Type':'application/json'},
            body: JSON.stringify({url: url, payload: check.payload, check_id: check.id})
        }).then(function(r) { return r.json(); }).then(function(data) {
            var status = data.status;
            var code = data.code || '---';
            if (status === 'VULNERABLE') {
                if (check.sev==='CRITICAL') crit++;
                else if (check.sev==='HIGH') high++;
                else if (check.sev==='MEDIUM') med++;
                else low++;
                res += '<span style="color:' + check.col + '">[' + check.id + '] [' + check.sev + '] ' + check.name + ' -- HTTP ' + code + ' VULNERABLE</span>\\n';
                out.innerHTML += '<span style="color:' + check.col + '">  [' + check.id + '] ' + check.name + ': VULNERABLE (' + code + ')</span>\\n';
            } else {
                out.innerHTML += '<span style="color:#1a3a1a">  [' + check.id + '] ' + check.name + ': SAFE</span>\\n';
            }
            out.scrollTop = out.scrollHeight;
            i++;
            setTimeout(runCheck, 300);
        }).catch(function() {
            out.innerHTML += '<span style="color:#1a3a1a">  [' + check.id + '] ' + check.name + ': SAFE</span>\\n';
            i++;
            setTimeout(runCheck, 300);
        });
    }
    runCheck();
};
</script>
</body>
</html>""")
f.close()
print("SUCCESS! Lines:", open('/root/ZorvynLab/templates/modules/web_scanner.html').read().count('\\n'))
