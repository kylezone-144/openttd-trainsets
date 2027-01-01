"""Compare v2 purchase-side drawings with the current compiled sprite layout."""
from PIL import Image,ImageDraw
from lineup import ROOT, BY_ID, font, frame, dest
from gg1 import ZOOM_IDS

def zoom_side(i,d=6):
    assert d in (2,6)
    w=BY_ID[i].length*16
    x=128 if d==6 else 0
    y=ZOOM_IDS.index(i)*72
    with Image.open(ROOT/"gfx/gg1_32.png") as sheet:
        return sheet.crop((x,y,x+w,y+72))

def plate():
    paper,ink,red,gold="#f8f1df","#112f2c","#812c28","#dfbd79"
    out=Image.new("RGB",(1120,994),paper)
    pen=ImageDraw.Draw(out)
    def title(x,y,txt,size,c=ink,face="arialbd",anchor="lm"):
        pen.text((x,y),str(txt),font=font(face,size),fill=c,anchor=anchor)
    def sprite(pic,x,y,k):
        p=pic.resize((pic.width*k,pic.height*k),Image.Resampling.NEAREST)
        out.paste(p,(x-p.width//2,y-p.height),p)
    pen.rectangle((0,0,1120,85),fill=ink)
    title(36,41,"Pennsylvania Railroad",39,paper,"georgiab")
    title(1084,42,"ELECTRIC LINES    /    SIDE ELEVATIONS",18,gold,anchor="rm")
    pen.rectangle((0,86,1120,90),fill=gold)
    for i,centre,name in ((26,303,"GG1   ·   4935"),(21,837,"P5b   ·   4702")):
        sprite(zoom_side(i),centre,397,4)
        title(centre,425,name,21,red,"georgiab","mm")
    pen.rectangle((36,462,1084,504),fill=ink)
    title(52,482,"NORMAL ZOOM",17,paper)
    for x in (290,818):
        title(x,482,"Earlier",17,gold,anchor="mm")
        title(x+183,482,"Revised",17,paper,anchor="mm")
    old=Image.open(ROOT/"gfx/profiles_v2.png")
    for j,i in enumerate((5,13,19,21,26,27,31,34)):
        pic=frame(i)
        x=36+528*(j//4)
        y=505+114*(j%4)
        title(x+16,y+60,BY_ID[i].code,22,red,"georgiab")
        title(x+16,y+84,BY_ID[i].year,16,ink,"arial")
        sprite(old.crop((0,18*(i-1),pic.width,18*i)),x+254,y+98,5)
        sprite(pic,x+437,y+98,5)
        pen.line((x,y+98,x+520,y+98),fill="#c8b998",width=2)
    out.save(dest/"electric_profiles.png")
    out=Image.new("RGB",(910,1000),paper)
    pen=ImageDraw.Draw(out)
    pen.rectangle((0,0,910,76),fill=ink)
    title(34,37,"From boxcab to center cab",33,paper,"georgiab")
    title(873,39,"PRR   /   ELECTRICS",16,gold,anchor="rm")
    for j,(i,name,desc) in enumerate(((19,"P5a","Boxcab   ·   1932"),
                                    (21,"P5b","Powered trucks   ·   4702"),
                                    (20,"P5a Modified","Center cab   ·   4780"),
                                    (26,"GG1","Five stripes   ·   4935"))):
        y=80+j*228
        title(34,y+103,name,26,red,"georgiab")
        title(34,y+140,desc,17,ink,"arial")
        sprite(zoom_side(i),624,y+218,3)
        pen.line((32,y+218,878,y+218),fill="#c8b998",width=2)
    out.save(dest/"p5_family.png")
    p=zoom_side(21)
    detail=Image.new("RGB",p.size,paper)
    detail.paste(p,mask=p)
    detail.resize((576,432),Image.Resampling.NEAREST).save(dest/"p5b_detail.png")

if __name__=="__main__":plate()
