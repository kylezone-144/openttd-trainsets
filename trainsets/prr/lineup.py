"""Draw an illustrated roster plate with the exact normal-zoom NewGRF frames."""
import csv
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont
from stock import ROOT,BY_ID,FLEET
from build import boxes, states

dest=ROOT/"dist"
source=Image.open(ROOT/"gfx/pennsy32.png")
with (dest/"roster.csv").open(encoding="utf-8-sig") as f:
    roster={int(r["ID"]):r for r in csv.DictReader(f)}

def frame(i,d=6,s=0):
    v=BY_ID[i]
    assert s<len(states(v))
    y=int(roster[i]["Sprite row Y"])+30*s
    x,w,h,*_=list(boxes(v.length))[d]
    return source.crop((x,y,x+w,y+h))

@lru_cache(None)
def font(name,sz):
    try:return ImageFont.truetype(name+".ttf",sz)
    except OSError:
        return ImageFont.truetype("DejaVuSerif.ttf" if "georgia" in name else "DejaVuSans.ttf",sz)

def plate():
    green,oxblood,gold,paper,ink,light,faint="#112f2c","#812c28","#dfbd79","#f8f1df","#182d29","#59635c","#cabfa6"
    W,H=1376,1060
    im=Image.new("RGB",(W,H),paper)
    d=ImageDraw.Draw(im)
    def label(x,y,txt,name,sz,colour,a="lm"):
        d.text((x,y),str(txt),font=font(name,sz),fill=colour,anchor=a)
    def rule(x,y,X,c,h=1):d.rectangle((x,y,X,y+h-1),fill=c)
    def place(pic,x,ground,k):
        p=pic.resize((pic.width*k,pic.height*k),Image.Resampling.NEAREST)
        im.paste(p,(x,ground-p.height),p)
        return x+p.width
    d.rectangle((0,0,W,142),fill=green)
    rule(0,142,W,gold,5)
    rule(0,150,W,oxblood,2)
    for y0 in (38,46,54):
        rule(48,y0,147-(y0-38)*2,gold,2)
        rule(W-147+(y0-38)*2,y0,W-48,gold,2)
    label(W//2,46,"P E N N S Y L V A N I A    R A I L R O A D","arialbd",20,gold,"mm")
    label(W//2,96,"Electric Lines","georgiab",65,paper,"mm")
    label(47,101,"1862   —   1967","georgia",21,paper)
    label(W-47,101,"OpenTTD    /    NewGRF","georgia",21,paper,"rm")
    samples=[
      ("1910","Penn Station","DD1 pair   ·   P70 coaches",[5,90,90,90,90]),
      ("1932","Paoli local","MP54E3   ·   MP54T trailer",[45,54,45,54,45,54]),
      ("1939","Main line","P5a   ·   PB70   ·   P70   ·   POC70",[20,161,108,112,187]),
      ("1952","Congressional","GG1   ·   P85H   ·   PP85   ·   POC85B",[27,130,130,191,189]),
      ("1967","Metroliner trials","MP85E4   ·   MPC85E5   ·   MPB85E5",[67,67,68,67,69])]
    for j,(date,name,desc,series) in enumerate(samples):
        y=155+j*144
        if j:rule(47,y,W-47,faint)
        label(47,y+34,date,"arialbd",18,oxblood)
        label(46,y+68,name,"georgiab",29,ink)
        label(47,y+103,desc,"arial",17,light)
        ground=y+113
        x0=357
        x=x0
        for p,i in enumerate(series):
            v=BY_ID[i]
            state=0
            if v.motorcar and p>0:state=1 if p==len(series)-1 else 2
            pic=frame(i,6,state)
            end=place(pic,x,ground,6)
            if p<len(series)-1:
                rule(end,ground-14,end+2,"#3d4242",6)
            x=end+3
        rule(x0-12,ground,W-47,"#6a6761",3)
        rule(x0-12,ground+3,W-47,"#9d9380",2)
        for z in range(x0-11,W-50,16):rule(z,ground+5,z+8,"#a3977c",3)
    rule(47,875,W-47,oxblood,2)
    label(47,909,"Motive power","georgiab",24,green)
    label(47,946,"Selected classes","georgiai",18,light)
    for j,i in enumerate([13,19,26,31,33,34]):
        c=298+186*j
        pic=frame(i,5)
        place(pic,c-pic.width*2,981,4)
        label(c,1002,BY_ID[i].code,"arialbd",17,green,"mm")
    rule(0,1024,W,green,36)
    label(47,1042,"ORIGINAL PIXEL ART     /     SELECTED FORMATIONS","arialbd",13,paper)
    label(W-47,1042,f"{len(FLEET)} PURCHASE OPTIONS      •      NORMAL ZOOM ART SHOWN ENLARGED","arialbd",13,gold,"rm")
    im.save(dest/"lineup.png")

def index():
    """Compact visual index, arranged in reading order within each family."""
    parts=list(dict.fromkeys(v.section for v in FLEET))
    lines=sum((sum(v.section==s for v in FLEET)+5)//6 for s in parts)
    w,h=1536,100+lines*114+len(parts)*54+22
    im=Image.new("RGB",(w,h),"#f8f1df")
    d=ImageDraw.Draw(im)
    d.rectangle((0,0,w,98),fill="#112f2c")
    d.text((32,46),"Pennsylvania Railroad",font=font("georgiab",40),fill="#f8f1df",anchor="lm")
    d.text((w-32,49),"ELECTRIC LINES    /    VEHICLE INDEX     •     1862–1967",font=font("arialbd",19),fill="#dfbd79",anchor="rm")
    y=100
    for section in parts:
        models=[v for v in FLEET if v.section==section]
        d.rectangle((0,y,w,y+48),fill="#822e27")
        d.text((32,y+23),section,font=font("georgiab",22),fill="#fff4dd",anchor="lm")
        d.text((w-32,y+23),str(len(models)),font=font("arialbd",20),fill="#fff4dd",anchor="rm")
        y+=54
        for j,v in enumerate(models):
            x=133+j%6*254
            top=y+j//6*114
            profile=frame(v.id)
            p=profile.resize((profile.width*4,72),Image.Resampling.NEAREST)
            im.paste(p,(x-p.width//2,top),p)
            d.text((x,top+91),f"{v.code}   ·   #{v.id}",font=font("arialbd",16),fill="#143732",anchor="mm")
        y+=(len(models)+5)//6*114
    im.save(dest/"vehicle_index.png")

if __name__=="__main__":
    plate()
    index()
