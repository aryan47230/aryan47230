import subprocess, sys, os, re, collections, json
root = sys.argv[1]
LANG = {'.sv':'SystemVerilog','.svh':'SystemVerilog','.v':'Verilog','.c':'C','.h':'C','.cpp':'C++','.hpp':'C++','.cc':'C++',
        '.asm':'LC-3 Assembly','.py':'Python','.js':'JavaScript','.jsx':'JavaScript','.cjs':'JavaScript','.ts':'TypeScript','.tsx':'TypeScript',
        '.html':'HTML','.css':'CSS','.tcl':'Tcl','.ps1':'PowerShell','.java':'Java','.kt':'Kotlin','.m':'MATLAB'}
SKIP = re.compile(r'(three\.min\.js|node_modules|/vendor/|\.gen/|_sim_netlist|_stub\.|/ip/|package-lock)')
lines = collections.Counter(); commits = 0; repos = 0; per_repo = {}
for r in sorted(os.listdir(root)):
    p = os.path.join(root, r)
    out = subprocess.run(['git','-C',p,'log','--all','--no-merges','--numstat','--format=@@%ae|%an'],capture_output=True,text=True,encoding='utf-8',errors='ignore').stdout
    mine = False; c = 0
    for ln in out.splitlines():
        if ln.startswith('@@'):
            e, n = ln[2:].split('|',1)
            mine = e.lower()=='aryan15@illinois.edu' or n.lower() in ('aryan47230','aryan15','aryan')
            c += mine; continue
        if not mine or not ln.strip(): continue
        a, d, f = ln.split('\t', 2)
        if a == '-' or SKIP.search(f): continue
        ext = os.path.splitext(f)[1].lower()
        if ext in LANG: lines[LANG[ext]] += int(a)
    commits += c; repos += c > 0; per_repo[r] = c
json.dump({'lines':lines.most_common(),'commits':commits,'repos':repos,'per_repo':per_repo}, sys.stdout, indent=1)
