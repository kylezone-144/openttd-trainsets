"""Four-times zoom side elevations. Original art with the normal anchor scaled by four."""
from PIL import Image,ImageDraw
from nml.palette import raw_palette_data
import art

LETTERS={"P":(6,5,6,4,4),"E":(7,4,6,4,7),"N":(5,7,7,5,5),"S":(7,4,7,1,7),
         "Y":(5,5,2,2,2),"L":(4,4,4,4,7),"V":(5,5,5,5,2),"A":(2,5,7,5,5),
         "I":(7,2,2,2,7),"4":(5,5,7,1,1),"8":(7,5,7,5,7),"0":(7,5,5,5,7),
         "9":(7,5,7,1,7),"3":(7,1,3,1,7),"5":(7,4,7,1,7),"2":(7,1,7,4,7),
         "1":(2,6,2,2,7),"7":(7,1,2,2,2),"6":(7,4,7,5,7)}

def draw(v,east=False):
    # Token palette keeps livery, weathering and light placement consistent on all blitters.
    im=Image.new("P",(128,72),ord("."))
    d=ImageDraw.Draw(im)
    def line(c,*pts,width=1):d.line(pts,fill=ord(c),width=width)
    def box(c,*coords):d.rectangle(coords,fill=ord(c))
    def oval(c,x,y,r):d.ellipse((x-r,y-r,x+r,y+r),fill=ord(c))
    def poly(c,*pts):d.polygon(pts,fill=ord(c))
    def typeface(s,x,y,c="W",pitch=4):
        for ch in s:
            for j,bits in enumerate(LETTERS[ch]):
                for i in range(3):
                    if bits & (4>>i):d.point((x+i,y+j),fill=ord(c))
            x+=pitch

    box("1",2,53,63,61)
    for x in (9,21,34,45,56):
        r=5 if x<26 else 7
        y=71-r
        oval("0",x,y,r)
        oval("4",x,y,r-1)
        oval("1",x,y,r-2)
        if x>=26:
            for dx,dy in ((4,4),(4,-4),(5,0),(0,5)):
                line("3",x-dx,y-dy,x+dx,y+dy)
        line("2",x-r+1,y,x+r-1,y)
        box("3",x-2,y-3,x+2,y+1)
        line("6",x-2,y-3,x+2,y-3)
        box("1",x-1,y-1,x+1,y+1)
        d.point((x,y),fill=ord("6"))
    line("3",4,65,9,61,21,61,25,65,width=2)
    line("5",6,60,20,60,25,62)
    line("4",27,58,60,58,61,60)
    box("2",0,60,5,62)
    box("0",1,63,3,66)
    for x in (29,40,51,61):
        box("2",x-1,58,x+1,65)
        line("4",x-1,60,x+1,60)

    # F406591 proportions, deep side panels, scalloped windscreen and low hoods.
    outline=(3,55,5,32,7,28,10,27,34,28,38,23,41,22,63,22,63,56,3,56)
    poly("a",*outline)
    poly("c",4,51,6,32,9,28,34,29,39,24,63,23,63,52)
    poly("d",6,34,8,29,35,29,40,24,63,24,63,28,39,28,35,32,9,31)
    poly("b",4,53,5,45,63,44,63,55,4,55)
    line("f",6,31,9,28,34,29,39,23,63,23)
    line("e",7,33,34,33,38,28,39,28)
    line("W",9,31,19,31)
    line("3",6,35,5,46)
    line("V",4,55,63,55)
    line("2",2,57,63,57)
    line("6",2,56,22,56)
    if v.id==25:
        for x in (9,22,32,42,54,62):
            for y in range(34,55,3):d.point((x,y),fill=ord("e"))
        line("h",40,22,63,22)
    if v.id in (27,28):
        poly("a",12,34,30,34,32,38,12,38)
        for x in range(13,30,2):line("I",x,35,x,37)
    poly("a",35,34,39,26,46,26,46,36,36,36)
    poly("k",36,33,40,26,45,27,45,34,36,34)
    poly("i",38,32,41,27,45,27,45,31)
    line("n",41,26,41,34)
    line("N",38,30,40,27,45,27)
    line("l",37,34,40,34)
    line("4",47,26,47,52,52,52,52,26,47,26)
    box("n",48,28,50,33)
    line("j",49,31,50,30)
    for y in (52,55,58,61,64):
        line("3",48,y,51,y)
        line("6",48,y,50,y)
    box("a",54,27,59,35)
    for y in (28,30,32,34):line("5",55,y,58,y)
    if v.id==28:
        line("W",4,49,10,43,17,41,63,41,width=5)
        line("X",4,47,10,41,17,39,63,39)
    else:
        for i in range(5):
            line("X" if i==0 else "W",4,47+i*2,9,42+i*2,16,39+i*2,29,38+i*2,63,38+i*2)
    for x in (47,52):
        line("b",x,37,x,47)
    # Mirror the sheet metal only. Lettering, equipment and lamps keep their orientation.
    im.paste(im.crop((0,0,64,72)).transpose(Image.Transpose.FLIP_LEFT_RIGHT),(64,0))
    poly("G",60,28,67,28,66,31,65,35,62,35,61,31)
    poly("R",61,29,66,29,65,31,64,34,63,34,62,31)
    line("Y",62,30,65,30)
    typeface("PENNSYLVANIA",35,48,pitch=5)
    number={25:"4800",26:"4935",27:"4876",28:"4921"}[v.id]
    typeface(number,16,48);typeface(number,97,48)
    for x in (20,107):
        for t in (-8,8):
            box("2",x+t-1,23,x+t+1,26)
            line("T",x+t-2,24,x+t+2,24)
        line("3",x-11,22,x+11,22,width=2)
        line("6",x-9,21,x+9,21)
        if (x<64)==east:
            line("1",x-6,21,x-14,13,x-2,4,x+2,4,x+14,13,x+6,21,width=2)
            line("5",x-6,20,x-13,13,x-2,5)
            line("4",x+6,20,x+13,13,x+2,5)
            line("2",x-5,4,x+5,4,width=2)
            line("7",x-4,3,x+4,3)
            line("3",x-12,13,x+12,13)
        else:
            line("1",x-10,20,x-14,18,x+13,18,x+8,21)
            line("5",x-9,19,x+9,19)
    for x in (57,69):
        box("3",x,20,x+2,21)
        line("5",x-1,20,x+3,20)
    lamp=122 if east else 5
    box("Y",lamp-1,35,lamp+1,36)
    d.point((lamp,35),fill=ord("L"))
    return im

def p5(v,east=False):
    im=Image.new("P",(96,72),ord("."))
    d=ImageDraw.Draw(im)
    def ln(c,*pts,width=1):d.line(pts,ord(c),width)
    def rect(c,*pts):d.rectangle(pts,ord(c))
    # Three large drivers flanked by a two-axle truck at either end.
    rect("1",3,52,92,60)
    rect("0",0,62,95,64)
    for x in (8,21,32,48,64,74,87):
        r=7 if x in (32,48,64) else 5
        y=71-r
        for radius,c in ((r,"0"),(r-1,"4"),(r-2,"1")):
            d.ellipse((x-radius,y-radius,x+radius,y+radius),fill=ord(c))
        rect("3",x-3,y-4,x+3,y+1)
        rect("5",x-2,y-3,x+1,y)
        rect("2",x-1,y-2,x,y-1)
    for x in (8,74):
        ln("3",x-3,63,x+4,60,x+10,60,x+16,63,width=2)
        if v.id==21:
            ln("4",x+2,64,x+11,64)
            rect("3",x+4,65,x+9,68)
        else:
            ln("5",x,63,x+12,63)
    for x in (32,48):
        ln("4",x+3,62,x+6,64,x+10,64,x+13,62)
        ln("2",x+1,58,x+15,58,width=2)
    rect("b",3,29,92,52)
    rect("e",3,27,92,29)
    rect("6",4,26,91,26)
    rect("c",4,31,91,43)
    for x in (6,85):
        rect("1",x-1,30,x+5,42)
        rect("k",x,31,x+4,40)
        ln("l",x,36,x,40,x+4,40)
        ln("i",x+2,31,x+2,40)
        ln("i",x,34,x+4,34)
        ln("i",x,37,x+4,37)
    for x in (13,18,24,30,40,52,62,68,74,79):
        rect("N",x,31,x+3,40)
        ln("I",x,41,x+3,41)
        if x in (40,52):continue
        rect("a",x,44,x+3,50)
        for y in (33,36,39,45,48):ln("1",x,y,x+3,y)
    ln("e",3,42,92,42)
    ln("3",1,53,94,53)
    ln("4",1,46,1,59,4,59)
    ln("5",94,46,94,59,91,59)
    d.polygon([(45,33),(50,33),(49,39),(46,39)],fill=ord("W"))
    rect("r",46,34,49,37)
    ln("X",47,35,48,35)
    if v.id==19:
        for x in (18,71):
            rect("c",x,31,x+6,40)
            rect("1",x+1,31,x+5,39)
            rect("k",x+2,32,x+4,38)
            ln("i",x+2,32,x+4,32)
    if v.id==20:
        # The 1934 modified P5a has a raised cab and short, riveted hoods.
        for x in range(48):
            i=min(x,8)
            y=(53,45,37,33,31,30,29,29,29)[i]
            if x>=24:y=max(21,29-(x-23))
            for u in (x,95-x):
                if x<43:
                    ln(".",u,20,u,52)
                    ln("b",u,y,u,52)
                    ln("d",u,y,u,min(52,y+4))
                    if y<36:ln("c",u,y+5,u,40)
                    ln("e",u,y,u,y+1)
                    if x>=5:ln("V",u,43,u,43)
                    if x in (10,20,39):
                        for j in range(35,43,3):d.point((u,j),ord("e"))
                else:
                    ln("c",u,21,u,30)
                    d.point((u,21),ord("e"))
        for x in (11,74):
            for y in (34,36,38):ln("1",x,y,x+10,y)
        for x in (30,56):
            rect("1",x,26,x+9,35)
            rect("k",x+1,27,x+8,34)
            ln("i",x+1,27,x+8,27,x+8,29)
            ln("d",x+5,27,x+5,34)
            ln("6",x,36,x+9,36)
        for x in (40,51):
            rect("1",x,26,x+4,42)
            rect("j",x+1,28,x+3,33)
            for y in (54,57,60):ln("5",x,y,x+4,y)
        for x in (6,75):
            for i,ch in enumerate("4780"):
                for j,row in enumerate(LETTERS[ch]):
                    for u in range(3):
                        if row & (4>>u):d.point((x+4*i+u,45+j),ord("W"))
    # Keep a dark letterboard between the two lower grille banks.
    rect("b",23,44,72,50)
    for i,ch in enumerate("PENNSYLVANIA"):
        for y,row in enumerate(LETTERS[ch]):
            for x in range(3):
                if row & (4>>x):
                    d.point((24+i*4+x,45+y),ord("W"))
    if v.id==20:
        ln("3",35,20,38,18,56,18,59,20)
    else:
        ln("3",30,23,39,23,41,21,55,21,57,23,65,23)
        for x in (38,58):
            ln("4",x,23,x,25)
    for x in ((16,79) if v.id==20 else (21,74)):
        for t in (-6,6):
            rect("2",x+t-1,22,x+t+1,25)
            ln("T",x+t-2,23,x+t+2,23)
            if v.id==20:rect("2",x+t-1,26,x+t+1,28)
        ln("2",x-9,21,x+9,21,width=2)
        ln("5",x-7,20,x+7,20)
        if (x<48)==east:
            for dx in (-1,1):
                ln("1",x+dx,8,x+dx*15,14,x+dx*4,21)
                ln("4",x+dx*2,8,x+dx*14,14,x+dx*3,20)
            ln("2",x-3,7,x+3,7)
            ln("7",x-2,6,x+2,6)
        else:
            ln("2",x-8,21,x-13,18,x+13,18,x+7,21)
            ln("5",x-9,19,x+9,19)
    rect("L",92 if east else 2,36,93 if east else 3,37)
    return im

ZOOM_IDS=(25,26,27,28,21,19,20)

def save(fleet):
    rows=[next(v for v in fleet if v.id==i) for i in ZOOM_IDS]
    rgba=Image.new("RGBA",(256,72*len(rows)))
    pal=Image.new("P",(256,144*len(rows)))
    pal.putpalette(raw_palette_data[0])
    for j,v in enumerate(rows):
        colors=dict(art.SWATCH,**dict(zip("abcdef",art.PAINT[v.paint])))
        for x in (0,128):
            grid=p5(v,x==0) if v.id in (19,20,21) else draw(v,x==0)
            for y in range(72):
                for u in range(grid.width):
                    c=chr(grid.getpixel((u,y)))
                    if c==".":continue
                    p,rgb=colors[c]
                    pos=(u+x,j*72+y)
                    rgba.putpixel(pos,(*bytes.fromhex(rgb),255))
                    pal.putpixel(pos,p)
                    pal.putpixel((u+x,j*72+y+len(rows)*72),199+"abcdef".index(c) if c in "abcdef" else p)
    pal.save("gfx/gg1_8.png")
    rgba.save("gfx/gg1_32.png")
