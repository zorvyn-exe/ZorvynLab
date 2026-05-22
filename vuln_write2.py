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
.bar-wrap{width:100%;background:#111;border-radius:4px;height:6px;margin-bottom:16px;display:none}
.bar{height:6px;background:#00ff41;border-radius:4px;width:0%;transition:width 0.3s}
</style>
</head>
<body>
<h2>>> MODULE 10 // VULNERABILITY SCANNER</h2>
<p class="sub">// Web Application Vulnerability Assessment — Zorvyn Lab</p>
<div class="stats">
<div class="card"><div class="num" style="color:#ff4444" id="v-crit">0</div><div class="lbl2">CRITICAL</div></div>
<div class="card"><div class="num" style="color:#ffaa00" id="v-high">0</div><div class="lbl2">HIGH</div></div>
<div class="card"><div class="num" style="color:#00aaff" id="v-med">0</div><div class="lbl2">MEDIUM</div></div>
<div class="card"><div class="num" style="color:#00ff41" id="v-low">0</div><div class="lbl2">LOW</div></div>
<div class="card"><div class="num" style="color:#00ff41" id="v-total">0</div><div class="lbl2">CHECKS</div></div>
</div>
<div class="box">
<span class="lbl">// TARGET URL</span>
<input id="v-url" placeholder="http://127.0.0.1:5000 or https://example.com" />
<button class="btn" id="v-scan-btn">[ START VULN SCAN ]</button>
<button class="btn btn2" id="v-clear-btn">[ CLEAR ]</button>
</div>
<div class="bar-wrap" id="v-bar-wrap"><div class="bar" id="v-bar"></div></div>
<div class="output" id="v-out">// Vulnerability Scanner ready.
// Enter target URL and click START VULN SCAN.</div>
<script>
var checks = [
{id:'V-001',name:'SQL Injection',sev:'CRITICAL',col:'#ff4444',path:'/?id=1 OR 1=1--'},
{id:'V-002',name:'XSS Test',sev:'HIGH',col:'#ff6666',path:'/?q=<script>alert(1)<'+'/script>'},
{id:'V-003',name:'Path Traversal',sev:'CRITICAL',col:'#ff4444',path:'/../../../etc/passwd'},
{id:'V-004',name:'Admin Panel',sev:'HIGH',col:'#ffaa00',path:'/admin'},
{id:'V-005',name:'PHPMyAdmin',sev:'HIGH',col:'#ffaa00',path:'/phpmyadmin'},
{id:'V-006',name:'Env File',sev:'CRITICAL',col:'#ff4444',path:'/.env'},
{id:'V-007',name:'Backup SQL',sev:'HIGH',col:'#ffaa00',path:'/backup.sql'},
{id:'V-008',name:'Config PHP',sev:'HIGH',col:'#ffaa00',path:'/config.php'},
{id:'V-009',name:'WP Login',sev:'MEDIUM',col:'#00aaff',path:'/wp-login.php'},
{id:'V-010',name:'Git Config',sev:'CRITICAL',col:'#ff4444',path:'/.git/config'},
{id:'V-011',name:'Robots.txt',sev:'LOW',col:'#00ff41',path:'/robots.txt'},
{id:'V-012',name:'Server Info',sev:'LOW',col:'#00ff41',path:'/server-info'},
{id:'V-013',name:'Upload Dir',sev:'MEDIUM',col:'#00aaff',path:'/uploads/'},
{id:'V-014',name:'htaccess',sev:'HIGH',col:'#ffaa00',path:'/.htaccess'},
{id:'V-015',name:'Server Root',sev:'LOW',col:'#00ff41',path:'/'}
];

document.getElementById('v-clear-btn').onclick = function() {
    document.getElementById('v-url').value = '';
    document.getElementById('v-out').textContent = '// Cleared.';
    document.getElementById('v-bar-wrap').style.display = 'none';
    document.getElementById('v-bar').style.width = '0%';
    ['v-crit','v-high','v-med','v-low','v-total'].forEach(function(x){document.getElementById(x).textContent='0';});
};

document.getElementById('v-scan-btn').onclick = function() {
    var url = document.getElementById('v-url').value.trim();
    var out = document.getElementById('v-out');
    if (!url) { out.textContent = '// ERROR: Enter a target URL'; return; }
    if (!url.startsWith('http')) { url = 'http://' + url; }
    var btn = document.getElementById('v-scan-btn');
    btn.disabled = true;
    btn.textContent = '[ SCANNING... ]';
    document.getElementById('v-bar-wrap').style.display = 'block';
    out.textContent = '';
    out.innerHTML = '<span style="color:#00aaff">// Target  : ' + url + '</span>' + "\\n";
    out.innerHTML += '<span style="color:#00aaff">// Checks  : ' + checks.length + '</span>' + "\\n";
    out.innerHTML += '<span style="color:#00ff41">// =====================================</span>' + "\\n";
    var crit=0,high=0,med=0,low=0,res='',i=0;
    function next() {
        if (i >= checks.length) {
            var tc = crit+high+med+low;
            document.getElementById('v-crit').textContent = crit;
            document.getElementById('v-high').textContent = high;
            document.getElementById('v-med').textContent = med;
            document.getElementById('v-low').textContent = low;
            document.getElementById('v-total').textContent = checks.length;
            out.innerHTML += "\\n" + '<span style="color:#00ff41">// =====================================</span>' + "\\n";
            out.innerHTML += '<span style="color:#00aaff">// SCAN DONE | Vulns: ' + tc + ' | Clean: ' + (checks.length-tc) + '</span>' + "\\n";
            out.innerHTML += res;
            if (tc > 0) {
                out.innerHTML += "\\n" + '<span style="color:#ffaa00">[!] Patch critical vulns immediately</span>' + "\\n";
                out.innerHTML += '<span style="color:#ffaa00">[!] Enable WAF and input validation</span>' + "\\n";
            } else {
                out.innerHTML += "\\n" + '<span style="color:#00ff41">// No vulns found. System looks clean!</span>' + "\\n";
            }
            btn.disabled = false;
            btn.textContent = '[ START VULN SCAN ]';
            document.getElementById('v-bar').style.width = '100%';
            return;
        }
        var c = checks[i];
        document.getElementById('v-bar').style.width = Math.round(((i+1)/checks.length)*100) + '%';
        fetch('/api/vuln-check', {
            method:'POST',
            headers:{'Content-Type':'application/json'},
            body: JSON.stringify({url:url, payload:c.path, check_id:c.id})
        }).then(function(r){return r.json();}).then(function(d){
            if (d.status === 'VULNERABLE') {
                if(c.sev==='CRITICAL')crit++;
                else if(c.sev==='HIGH')high++;
                else if(c.sev==='MEDIUM')med++;
                else low++;
                res += '<span style="color:'+c.col+'">['+c.id+'] ['+c.sev+'] '+c.name+' -- HTTP '+d.code+' FOUND</span>'+"\\n";
                out.innerHTML += '<span style="color:'+c.col+'">  ['+c.id+'] '+c.name+': VULNERABLE ('+d.code+')</span>'+"\\n";
            } else {
                out.innerHTML += '<span style="color:#1a3a1a">  ['+c.id+'] '+c.name+': SAFE</span>'+"\\n";
            }
            out.scrollTop = out.scrollHeight;
            i++; setTimeout(next, 200);
        }).catch(function(){
            out.innerHTML += '<span style="color:#1a3a1a">  ['+c.id+'] '+c.name+': SAFE</span>'+"\\n";
            i++; setTimeout(next, 200);
        });
    }
    next();
};
</script>
</body>
</html>""")
f.close()
print("SUCCESS! Lines:", open('/root/ZorvynLab/templates/modules/web_scanner.html').read().count('\\n'))
