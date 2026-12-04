import json, sys
d = json.load(open(sys.argv[1])); out = sys.argv[2]
COL = {'C++':'#f34b7d','C':'#555555','HTML':'#e34c26','Python':'#3572A5','SystemVerilog':'#DAE1C2','CSS':'#663399','JavaScript':'#f1e05a',
       'Tcl':'#e4cc98','TypeScript':'#3178c6','Verilog':'#b2b7f8','LC-3 Assembly':'#6E4C13','PowerShell':'#012456'}
langs = [(l, n) for l, n in d['lines'] if n >= 100]
tot = sum(n for _, n in langs)
W = 700; H = 120 + 26 * ((len(langs) + 1) // 2)
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
     '<style>text{font-family:Segoe UI,Ubuntu,Helvetica,Arial,sans-serif;fill:#a9b1d6}.t{fill:#E84A27;font-size:18px;font-weight:700}.s{font-size:12px}.b{fill:#c0caf5;font-weight:700;font-size:13px}</style>',
     f'<rect width="{W}" height="{H}" rx="10" fill="#1a1b27"/>',
     '<text x="25" y="35" class="t">Languages I\'ve written (incl. private Illinois coursework)</text>',
     f'<text x="25" y="56" class="s">{tot:,} lines added across {d["repos"]} repos · {d["commits"]} commits authored · from my own commits only</text>']
x = 25; bw = W - 50
for l, n in langs:
    w = bw * n / tot
    s.append(f'<rect x="{x:.1f}" y="70" width="{w:.1f}" height="10" fill="{COL.get(l,"#888")}"/>'); x += w
for i, (l, n) in enumerate(langs):
    cx = 25 + (i % 2) * 340; cy = 108 + (i // 2) * 26
    s.append(f'<circle cx="{cx+6}" cy="{cy-4}" r="6" fill="{COL.get(l,"#888")}"/>')
    s.append(f'<text x="{cx+20}" y="{cy}" class="b">{l}</text><text x="{cx+175}" y="{cy}" class="s">{100*n/tot:.1f}%  ·  {n:,} lines</text>')
s.append('</svg>')
open(out, 'w', encoding='utf-8').write('\n'.join(s))
