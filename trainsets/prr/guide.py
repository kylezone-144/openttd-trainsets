"""Generate an offline, searchable field guide from the exact compiled layout."""
from base64 import b64encode
from io import BytesIO
from html import escape
from pathlib import Path
import re
from PIL import Image
from stock import FLEET,BY_ID,ROOT,NUMBERS,MATCH
from lineup import frame,roster,states,dest
from profiles import ZOOM_IDS,zoom_side

def picture(pic,scale,alt):
    buf=BytesIO()
    pic.save(buf,format="PNG")
    return f'<img width="{pic.width*scale}" alt="{escape(alt)}" src="data:image/png;base64,{b64encode(buf.getvalue()).decode()}">'

def strip(i,k):
    views=[frame(i,d,k) for d in range(8)]
    out=Image.new("RGBA",(sum(im.width for im in views)+7*5,28))
    x=0
    for im in views:
        out.paste(im,(x,(28-im.height)//2))
        x+=im.width+5
    return picture(out,5,BY_ID[i].name+" • Eight directions")

def consist():
    out=Image.new("RGBA",(131,18))
    for j,i in enumerate([27,130,191,189]):
        out.paste(frame(i),(j*33,0))
    return picture(out,4,"Tuscan red GG1 and Congressional equipment")

def links(s):
    return re.sub(r"\[([^\]]+)\]\((https://[^\)]+)\)",r'<a href="\2" rel="noopener" target="_blank">\1</a>',escape(s))

def references():
    out=[]
    for line in (ROOT/"SOURCES.md").read_text(encoding="utf8").splitlines():
        if not line or line.startswith("# "):continue
        if line.startswith("## "):out.append("<h3>"+escape(line[3:])+"</h3>")
        elif line.startswith("- **"):
            out.append(f'<p id="ref{line[4]}"><strong>{line[4]}</strong> {links(line[7:])}</p>')
        else:out.append("<p>"+links(line)+"</p>")
    return "".join(out)

def item(v):
    i=v.id
    sec=escape(v.section)
    ref=" ".join('<a class="ref" href="#ref'+key+'">'+key+'</a>' for key in v.refs.split())
    reg=" · ".join(f"{code} ({n})" for part,code,n,b,ids in MATCH if i in ids)
    series=NUMBERS.get(i,"")
    art=int(roster[i]["First matching art ID"])
    same=[escape(u.code)+" #"+str(u.id) for u in FLEET if u.id!=i and int(roster[u.id]["First matching art ID"])==art]
    group=BY_ID[v.parent].name if v.parent!=i else "Primary listing"
    power=f"{v.hp:,} hp" if v.hp else "Hauled"
    load=f"{v.cap} "+("bags" if v.cargo=="MAIL" else "seats") if v.cap else "—"
    keys=escape(f"{v.code} {v.title} {v.year} #{i} {reg} {series} {v.cargo} {v.section}".lower())
    info=f'<p><b>Depot group</b> {escape(group)} &nbsp; · &nbsp; {v.weight} t &nbsp; · &nbsp; {v.length}/8 length &nbsp; · &nbsp; {"Electric rail" if v.hp else "Standard or electric rail"}</p>'
    if series:info+=f'<p><b>Road numbers or examples</b> {series}</p>'
    if reg:info+=f'<p><b>1954 register and listed quantities</b> {reg}</p>'
    if same:info+=f'<p><b>Same eight purchase views</b> {", ".join(same)}</p>'
    info+=f'<p><b>Reference notes</b> {ref}</p>'
    sheets=""
    if i in ZOOM_IDS:
        sheets+='<figure class="detail"><figcaption>4× side elevation</figcaption>'+picture(zoom_side(i),3,v.name+" • 4× side")+'</figure>'
    for j,state in enumerate(states(v)):
        label={'lead':'Leading','inner':'Intermediate','tail':'Trailing'}[state] if len(states(v))>1 else 'All views'
        sheets+=f'<figure><figcaption>{label}</figcaption>{strip(i,j)}</figure>'
    return f"""<details data-year="{v.year}" data-section="{sec}" data-keys="{keys}" id="v{i}">
<summary><span class="yr">{v.year}</span><span class="profile">{picture(frame(i),5,v.name)}</span>
<span class="name"><b>{escape(v.code)}</b><small>{escape(v.title)}</small></span>
<span class="stats"><span>{power}</span><span>{v.mph} mph</span><span>{load}</span></span>
<span class="id">#{i}</span><span class="plus" aria-hidden="true"></span></summary>
<div class="body"><h4>{sec}</h4>{sheets}{info}</div></details>"""

def build():
    html=(ROOT/"guide.html").read_text(encoding="utf-8")
    keys={k for v in FLEET for k in v.refs.split()}
    notes=references()
    assert all('id="ref'+k+'"' in notes for k in keys)
    options="".join(f'<option>{escape(s)}</option>' for s in dict.fromkeys(v.section for v in FLEET))
    table="\n".join(item(v) for v in FLEET)
    for k,s in {"TRAIN":consist(),"TOTAL":str(len(FLEET)),"NOTES":notes,"ROWS":table,"SECTIONS":options}.items():
        html=html.replace("@@"+k+"@@",s)
    assert "@@" not in html
    (dest/"field_guide.html").write_text(html,encoding="utf-8")
    print(len(FLEET),"listings,",len(keys),"source keys,",html.count("<figure>"),"eight-view rows")

if __name__=="__main__":build()
