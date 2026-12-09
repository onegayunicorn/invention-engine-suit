from xml.sax.saxutils import escape
def diagram(p):
 rows=p.get("components",[])[:8]; h=max(250,100+len(rows)*88); out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{h}" viewBox="0 0 900 {h}"><rect width="100%" height="100%" fill="#101923"/><text x="28" y="36" fill="#eaf2f8" font-size="20" font-family="Arial">Component registry · conceptual layout</text>']
 if not rows:out.append('<text x="30" y="90" fill="#a9bdcb" font-size="16">Add components to populate this view.</text>')
 for i,c in enumerate(rows):
  y=60+i*88
  out.append(f'<rect x="30" y="{y}" width="840" height="68" rx="9" fill="#1b2a38" stroke="#4d829b"/>')
  out.append(f'<text x="50" y="{y+26}" fill="#76d4cb" font-size="13">{escape(c["code"])}</text>')
  out.append(f'<text x="145" y="{y+27}" fill="#ffffff" font-size="17">{escape(c["name"])}</text>')
  out.append(f'<text x="145" y="{y+49}" fill="#a9bdcb" font-size="12">{escape(c["role"][:110])}</text>')
 out.append("</svg>");return "".join(out)
