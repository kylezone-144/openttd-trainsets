"""Original riverside display scene and reference sheet. No game assets needed."""
from pathlib import Path
from math import sin, sqrt
from random import Random
import sys
from PIL import Image, ImageDraw, ImageFont
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parents[1]/"shared"))
from art import KINDS
from draw import sprites
from stock import BY_ID

def views(kind):
    return sprites(BY_ID[220+KINDS.index(kind)])

OUT = ROOT/"dist"
OUT.mkdir(exist_ok=True)
NN = Image.Resampling.NEAREST


def train(paint):
    cars = Image.new("RGBA",(128,18))
    for i, kind in enumerate(KINDS):
        cars.alpha_composite(views(kind)[6].image(paint),(32*i,0))
    return cars


def viaduct():
    w,h = 196,104
    r=Random(429)
    im=Image.new("RGBA",(w,h),"#99bbba")
    p=ImageDraw.Draw(im)
    def rect(x,y,xx,yy,color):
        p.rectangle((x,y,xx,yy),"#"+color)
    def dot(x,y,col):
        p.point((x,y),"#"+col)
    def stroke(x,y,u,v,col):
        p.line((x,y,u,v),"#"+col)
    def oval(x,y,rx,ry,col):
        p.ellipse((x-rx,y-ry,x+rx,y+ry),"#"+col)

    # Haze and long trailing cloud banks over the eastern ridge.
    for y,c in [(6,"a8c7c0"),(11,"bed3c6"),(15,"d4dfc6"),(18,"f1dfb7"),
                (22,"f8d5a2"),(27,"f8c08c"),(31,"eba17b")]:
        rect(0,y,w,h,c)
    oval(144,19,10,10,"fff0bc")
    oval(144,19,8,8,"fff8d7")
    for x,y,span in [(18,7,39),(40,10,28),(108,8,19),(167,15,25),(132,22,17),(58,19,29),(75,21,18)]:
        for j in range(span//3):
            u=x+r.randint(-span//2,span//2)
            v=r.randint(1,3)
            oval(u,y-v//2,r.randint(2,6),v//2+1,"ffedc4")
        rect(x-span//2-4,y,x+span//2+5,y,"f8d8ac")
        rect(x-span//3,y+1,x+span//3,y+1,"e7b99a")
    for x,y in [(80,9),(87,12),(74,13)]:
        p.line(((x-2,y-1),(x,y),(x+2,y-1)), "#48616a")
    for j, (base,c,shade) in enumerate([(27,"c19186","dba289"),(32,"8b8383","ab8b82"),
                                        (45,"7b7779","a28780"),(52,"3e6064","526e69")]):
        for x in range(w):
            y=round(base+sin(x/13+j)*2+sin(x/6+2*j)+sin(x/30)*3-abs(x-119)*.05+r.uniform(-.7,.7))
            rect(x,y,x,58,shade)
            rect(x,y+r.randint(1,3),x,60,c)

    # River mills, apartment blocks and a bell tower.
    for x in range(82,138,5):
        roof = r.randint(29,38)
        rect(x,roof,x+4,46,"626576")
        rect(x+3,roof,x+5,44,"8a7574")
        for y in range(roof+1,38,2):
            dot(x+1,y,"e0a779")
    for x,y in [(96,19),(99,22),(114,26)]:
        rect(x,y,x+1,36,"795e61")
        stroke(x+1,y,x+1,31,"ae7768")
        stroke(x,y+1,x+1,y+1,"eebd88")
        for j in range(7):
            oval(x-2*j,y-2-j//2,1+j//3,1,"edd2b0")
    rect(121,26,125,38,"89605a")
    rect(124,26,125,36,"c38664")
    p.polygon([(120,26),(123,21),(126,26)],"#525360")
    dot(123,20,"525360")
    dot(123,28,"ffd894")

    # Water and the far bank behind the arches.
    rect(0,61,w,h,"d39970")
    for y,col in [(65,"f9d493"),(71,"e3ad7d"),(75,"b38570"),(79,"806e70"),
                  (83,"566579"),(89,"405c71"),(96,"294453")]:
        rect(0,y,w,h,col)
    for x in range(w):
        bank = int(65+abs(x-125)*.12+sin(x/18)*2+r.uniform(-1,1))
        rect(x,55,x,bank,"42515b")
        rect(x,bank-3,x,bank,"28424b")
    for _ in range(410):
        x,y=r.randrange(w),r.randrange(70,h)
        if abs(x-144)<r.randint(4,30):
            c=r.choice(["ffda91","fdb674","e89960"])
        else:
            c=r.choice(["547384","426077","263f52","82908e"])
        stroke(x,y,min(x+r.randint(0,6),w),y,c)

    # Stone viaduct. The lit masonry follows the arch rather than the deck.
    for x in range(w):
        dx=abs((x-2)%32-16)
        edge=round(78-sqrt(max(0,14**2-dx**2)))
        if dx>=14:
            edge=88
        rect(x,56,x,edge+2,"282836")
        rect(x,56,x,edge,"73534c")
        for y in range(58,edge):
            if (y%3==0 or (x+3*(y//3))%8==0) and r.random()<.55:
                dot(x,y,"584548")
        if dx<14:
            for z in range(3):
                dot(x,edge-z,"b8845f" if x%4 else "946449")
        elif dx==14:
            rect(x,76,x,86,"b37a56")
    for x in range(2,w,32):
        rect(x-3,73,x+3,87,"463842")
        rect(x,73,x+2,86,"855e50")
        rect(x+3,73,x+3,86,"c1845a")
        for y in (72,74,83,86):
            rect(x-4,y,x+4,y,"3b3540")
            rect(x-2,y,x+4,y,"ae7757")
        rect(x-5,87,x+5,89,"292e3d")
        for y in range(90,h):
            dx=r.randint(-3,1)
            stroke(x-4+dx,y,x+4+dx,y,r.choice(["293445","213548","344657"]))
    for y,c in enumerate(["2c2c38","aa7753","533e42","322e3a","c1895c","594044"],52):
        rect(0,y,w,y,c)
    for x in range(0,w,4):
        rect(x,53,x+1,54,"37303a")
    for x in range(0,w,8):
        rect(x,56,x,57,"382e34")

    # Catenary and the live wire meet the raised pantograph.
    for x in (-30,31,92,153):
        rect(x,22,x+1,51,"434451")
        stroke(x+1,23,x+1,50,"8c705b")
        stroke(x-3,27,x+6,27,"434451")
        stroke(x+1,32,x+6,27,"434451")
        rect(x-1,24,x+2,24,"3d3741")
        stroke(x+5,26,x+5,34,"454450")
        for u in range(61):
            y=25+round(5*sin(u*3.141593/61))
            dot(x+u,y,"545059")
            if u in (15,30,45):
                stroke(x+u,y,x+u,34,"656069")
    stroke(0,34,w,34,"323440")
    im.alpha_composite(train("brunswick"),(34,34))
    # Foreground trees on the banks.
    def tree(x,y,size,light):
        dark,mid,sun = light
        stroke(x,y,x,y-size,"282d36")
        for v in range(size):
            reach=max(0,int((size-v)*.3+sin(v*1.4)*1.4))
            u=y-v
            stroke(x-reach,u,x+reach,u,dark)
            for _ in range(reach):
                z=r.randint(-reach,reach)
                if z>=-1 or r.random()<.18:
                    dot(x+z,u,r.choice([mid,mid,sun if z>reach//2 else mid]))
    def bank(x,y,size,palette):
        a,b,c=palette
        for _ in range(16):
            u,v=x+r.randint(-size,size),y+r.randint(-size,size)
            rad=r.randint(2,5)
            oval(u,v,rad,rad,a)
            oval(u+1,v-2,rad-1,rad-1,b)
            stroke(u,v-rad-1,u+2,v-rad-1,c)
            dot(u+2,v-rad,c)
    pine=("1c3239","2c4b46","587256")
    flame=("85412e","bf592e","ed923e")
    for x in (2,9,19,179,187,195):
        tree(x,59,r.randint(19,43),pine)
    for x,y,size in [(6,68,16),(188,67,16),(171,90,14),(27,95,14),(52,106,9)]:
        bank(x,y,size,flame)
    for x in (1,8,16,28,37,183,190,196,162):
        tree(x,105,r.randint(21,48),pine)
    for x in (2,25,48,148,182,191):
        bank(x,106,9,("172938","2a4244","5c6d48"))
    im.convert("RGB").resize((w*7,h*7),NN).save(OUT/"keystone_limited.png")


def roster():
    page = Image.new("RGB",(1520,1030),"#f4efdf")
    p = ImageDraw.Draw(page)
    ink,red,gold,paper = "#143c33","#943a2a","#dba94b","#f4efdf"
    def label(x,y,string,font,size,colour=ink,anchor="lm"):
        for file in font:
            try:
                face=ImageFont.truetype(file,size)
                break
            except OSError:
                continue
        else:
            face=ImageFont.load_default(size)
        p.text((x,y),string,fill=colour,font=face,anchor=anchor)
    display=["georgiab.ttf","DejaVuSerif-Bold.ttf"]
    plain=["arialbd.ttf","DejaVuSans-Bold.ttf"]
    small=["consola.ttf","DejaVuSansMono.ttf"]
    def place(img,x,y,scale):
        g=img.resize((img.width*scale,img.height*scale),NN)
        page.paste(g,(x-g.width//2,y-g.height//2),g)
    p.rectangle((0,0,1519,128),fill=ink)
    p.rectangle((0,126,1519,131),fill=gold)
    for i in range(3):
        p.rectangle((46+7*i,54+10*i,146-7*i,58+10*i),fill=gold)
    p.polygon([(96,26),(132,66),(96,106),(60,66)],fill=gold)
    p.polygon([(96,33),(126,66),(96,99),(66,66)],fill=ink)
    label(96,65,"K",display,29,paper,"mm")
    label(176,60,"Keystone Limited",display,59,paper)
    label(1468,47,"NORTH AMERICAN ELECTRICS",plain,22,gold,"rm")
    label(1468,84,"PASSENGER EQUIPMENT   /   1955",small,21,paper,"rm")

    for i,name in enumerate(("Brunswick green","Tuscan red")):
        y=211+135*i
        label(50,y-5,name,display,23,ink if not i else red)
        label(50,y+27,"GOLD TRIM",small,16)
        place(train(("brunswick","tuscan")[i]),884,y,7)
        p.rectangle((436,y+63,1331,y+65),fill=ink)
        p.rectangle((436,y+68,1331,y+69),fill="#b49864")

    p.line((48,450,1472,450),fill=ink,width=2)
    label(52,484,"VEHICLE",plain,16,red)
    for j,title in enumerate(("N","NE","E","SE","S","SW","W","NW")):
        label(365+148*j,484,title,plain,16,red,"mm")
    for i,(name,spec) in enumerate([
            ("K-6 Broadwing","1947    4,620 hp"),
            ("Chair Car","1948    64 seats"),
            ("Vista Dome","1950    48 seats"),
            ("Observation Lounge","1949    36 seats")]):
        y=569+115*i
        p.line((48,y-58,1472,y-58),fill="#bebba6",width=1)
        label(52,y-11,name,display,21)
        label(52,y+20,spec,small,17)
        for j,grid in enumerate(views(KINDS[i])):
            place(grid.image(),365+148*j,y,3)
    p.line((48,973,1472,973),fill=ink,width=2)
    label(52,1002,"ELECTRIC   /   100 MPH   /   148 SEATS AS SHOWN",small,17)
    label(1468,1002,"NATIVE SIZE",small,16,red,"rm")
    place(train("brunswick"),1265,1001,1)
    page.save(OUT/"keystone_roster.png")


if __name__ == "__main__":
    viaduct()
    roster()
