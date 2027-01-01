"""Render shareable plates directly from the PRR's own NewGRF sprite sheets."""
import math
from random import Random
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from PIL import Image, ImageDraw
from lineup import ROOT, BY_ID, frame, font
from profiles import zoom_side

gallery = ROOT / "previews"
SIZES = {"gg1.png":(2560,1600), "liveries.png":(2560,1920),
         "p5.png":(2560,1920), "electrics.png":(3200,3140),
         "trains.png":(2560,1720)}
CUTOUTS = {19:"p5a",20:"p5a-modified-4780",21:"p5b-4702",25:"gg1-4800",
           26:"gg1-4935",27:"gg1-4876",28:"gg1-4921"}
for i,name in CUTOUTS.items():
    SIZES["sprites/"+name+".png"]=(BY_ID[i].length*256,1152)
archive=ROOT/"dist/prr_previews.zip"
INK, PAPER, GOLD, RED = "#112f2c", "#faf2dc", "#e5bf77", "#882f27"


def put(im, text, x, y, size, color=INK, face="arialbd", anchor="mm", limit=None):
    pen = ImageDraw.Draw(im)
    while limit and pen.textlength(text, font=font(face, size)) > limit:
        size -= 1
    pen.text((x,y),text,font=font(face,size),fill=color,anchor=anchor)


def sprite(im,pic,cx,baseline,k):
    p=pic.resize((pic.width*k,pic.height*k),Image.Resampling.NEAREST)
    im.paste(p,(cx-p.width//2,baseline-p.height),p)


def poster():
    # Original poster scene on a second, finer grid behind the unaltered engine.
    scene=Image.new("RGB",(320,200))
    draw=ImageDraw.Draw(scene)
    rng=Random(4876)
    def block(x,y,w,h,c):
        draw.rectangle((x,y,x+w-1,y+h-1),fill=c)
    def wire(points,c):
        draw.line(points,fill=c)
    for y in range(160):
        t=min(y/95,1)
        tone=tuple(round(a+(b-a)*t) for a,b in zip((242,226,181),(246,149,86)))
        block(0,y,320,1,tone)
    draw.ellipse((198,55,266,123),fill="#ffebaf")
    for x,y,w in [(19,55,53),(77,65,32),(2,71,58),(117,76,41),
                  (242,72,55),(273,64,38),(185,80,29)]:
        for t in range(10):
            z=rng.randrange(w)
            block(x+z,y-rng.randrange(4),rng.randrange(6,19),2,"#ffcf8c")
        block(x,y+1,w+12,1,"#ffda9b")
    # Overlapping wooded ridges above a river.
    for j,(tone,height) in enumerate([("#d68c63",89),("#b76e55",102),
                                  ("#755a53",114),("#48575a",127)]):
        for x in range(320):
            y=height+round(7*math.sin(x/23+j*1.9)+3*math.cos(x/9+j))
            y+=rng.randint(-1,1)
            if j>=2:
                y-=round(10*(abs(x-160)/160)**3)
            block(x,y,1,160-y,tone)
            if j>=2 and rng.random()<0.4:
                h=rng.randint(2,6)
                block(x,y-h,1,h+2,tone)
                block(x-1,y-h//2,3,h,tone)
    block(0,135,320,39,"#9a8571")
    for _ in range(130):
        block(rng.randrange(320),rng.randint(135,164),rng.randint(2,29),1,
              rng.choice(["#d1a675","#606967","#b58b69"]))
    for side in [0,1]:
        for n in range(100):
            x=319-n if side else n
            y=143+n//6+rng.randint(-1,2)
            block(x,y,1,175-y,"#2e4846")
            if n<45:
                h=rng.randint(8,31)
                block(x,y-h,1,h,"#2e4846")
                for a in range(3, h, 3):
                    r=rng.randint(1,1+a//5)
                    block(x-r,y-h+a,r*2+1,2,"#2e4846")
    # Latticed supports and a messenger wire above the straight contact wire.
    metal="#374445"
    for x in (21,294):
        block(x,30,1,141,metal)
        block(x+4,30,1,141,metal)
        for y in range(35,167,8):
            wire([(x,y),(x+4,y+4),(x,y+8)],metal)
        block(x-4,34,13,2,metal)
        block(x-2,31,2,3,metal)
        block(x+6,31,2,3,metal)
        block(x-1,48,7,2,metal)
        block(x-2,163,9,8,"#253739")
    wire([(0,36),(21,34),(75,40),(127,43),(190,43),(244,40),(298,34),(319,36)],metal)
    for x,y in [(21,34),(48,37),(75,40),(101,41),(127,43),(159,43),
                (190,43),(217,42),(244,40),(271,37),(298,34)]:
        block(x,y,1,50-y,metal)
    block(0,50,320,1,metal)
    for x in range(320):
        y=rng.randint(159,163)
        block(x,y,1,171-y,"#233838")
        if x%3==0:block(x,y-1,1,3,"#233838")
    block(0,171,320,1,"#dcc196")
    block(0,172,320,2,"#24282c")
    block(0,174,320,1,"#987653")
    block(0,175,320,25,INK)
    for x in range(0,320,8):
        block(x,175,5,2,"#5f5546")
    block(0,180,320,1,GOLD)
    im=scene.resize(SIZES["gg1.png"],Image.Resampling.NEAREST)
    sprite(im,zoom_side(27),1280,1368,14)
    put(im,"P E N N S Y L V A N I A    R A I L R O A D",1280,84,50,RED)
    put(im,"Electric Lines",1280,219,170,INK,"georgiab")
    put(im,"GG1   ·   No. 4876",84,1520,63,PAPER,"georgiab","lm")
    put(im,"OPENTTD    /    TUSCAN RED    /    FIVE STRIPES",2476,1524,40,GOLD,"arialbd","rm")
    im.save(gallery/"gg1.png")


def sheet(filename,title,subtitle):
    im=Image.new("RGB",SIZES[filename],PAPER)
    w,h=im.size
    d=ImageDraw.Draw(im)
    d.rectangle((0,0,w,206),fill=INK)
    d.rectangle((0,206,w,214),fill=GOLD)
    d.rectangle((0,218,w,221),fill=RED)
    put(im,title,80,98,84,PAPER,"georgiab","lm",w-1120)
    put(im,"PENNSYLVANIA RAILROAD",w-80,76,42,GOLD,"arialbd","rm")
    put(im,subtitle,w-80,135,35,PAPER,"arial","rm")
    d.rectangle((0,h-78,w,h),fill=INK)
    put(im,"OPENTTD     /     ELECTRIC LINES",80,h-39,30,GOLD,"arialbd","lm")
    put(im,"github.com/kylezone-144/openttd-trainsets",w-80,h-39,30,PAPER,"arial","rm")
    return im


def comparisons():
    for name,heading,desc,items in [
        ("liveries.png","The GG1","1934 – 1955    /    Side elevations",[
            (25,"No. 4800","Old Rivets"),(26,"No. 4935","Welded body, five stripes"),
            (27,"No. 4876","Tuscan red, five stripes"),(28,"No. 4921","Single broad stripe")]),
        ("p5.png","The P5 family","Boxcabs and center cabs    /    GG1 for scale",[
            (19,"P5a","Original boxcab"),(21,"P5b","No. 4702, powered trucks"),
            (20,"P5a Modified","No. 4780, center cab"),(26,"GG1","No. 4935, articulated frame")])]:
        im=sheet(name,heading,desc)
        d=ImageDraw.Draw(im)
        for n,(i,label,note) in enumerate(items):
            y=236+393*n
            pic=zoom_side(i)
            put(im,label,96,y+155,68,RED,"georgiab","lm",660)
            put(im,note,98,y+231,42,INK,"arial","lm",640)
            sprite(im,pic,1216,y+362,5)
            # The three-quarter view uses the normal game sprite.
            sprite(im,frame(i,5),2128,y+322,11)
            d.line((80,y+362,2480,y+362),fill="#beac89",width=3)
        im.save(gallery/name)


def roster():
    im=sheet("electrics.png","Electric locomotives","36 purchase options    /    Normal zoom sprites")
    for n in range(36):
        i=n+1
        v=BY_ID[i]
        x,y=330+n%6*508,260+n//6*467
        sprite(im,frame(i),x,y+276,14)
        ImageDraw.Draw(im).line((x-236,y+277,x+236,y+277),fill="#beac89",width=3)
        put(im,v.code,x,y+333,48,RED,"georgiab")
        put(im,v.title,x,y+393,32,INK,"arial",limit=455)
    im.save(gallery/"electrics.png")


def trains():
    im=sheet("trains.png","Passenger trains","Five formations    /    Normal zoom sprites")
    for n,(heading,ids) in enumerate([
        ("Penn Station",[5,90,90,90,90]),
        ("Paoli local",[45,54,45,54,45,54]),
        ("Main line",[20,161,108,112,187]),
        ("Congressional",[27,130,130,191,189]),
        ("Metroliner trials",[67,67,68,67,69])]):
        y=244+n*276
        put(im,heading,80,y+125,54,RED,"georgiab","lm",498)
        put(im,BY_ID[ids[0]].code,82,y+195,37,INK,"arialbd","lm")
        x=650
        for j,i in enumerate(ids):
            state=(1 if j==len(ids)-1 else 2) if j and BY_ID[i].motorcar else 0
            pic=frame(i,6,state)
            if j:ImageDraw.Draw(im).rectangle((x-6,y+219,x+2,y+230),fill=INK)
            sprite(im,pic,x+pic.width*5,y+248,10)
            x+=pic.width*10+6
        assert x<2510
        ImageDraw.Draw(im).line((636,y+249,2480,y+249),fill="#968c78",width=5)
    im.save(gallery/"trains.png")


def export():
    gallery.mkdir(exist_ok=True)
    (gallery/"sprites").mkdir(exist_ok=True)
    poster()
    comparisons()
    roster()
    trains()
    for i,name in CUTOUTS.items():
        path="sprites/"+name+".png"
        zoom_side(i).resize(SIZES[path],Image.Resampling.NEAREST).save(gallery/path)
    with ZipFile(archive,"w") as z:
        for path in SIZES:
            z.writestr(ZipInfo(path),(gallery/path).read_bytes(),compress_type=ZIP_DEFLATED)
    print("Wrote",len(SIZES),"PNG files and",archive.name)

if __name__=="__main__":
    export()
