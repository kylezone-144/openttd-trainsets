"""Native electric locomotive drawings for the PRR. Coordinates are screen pixels."""
import art
from art import Grid

# PRR dark green locomotive enamel, warm roof paint and muted gold lettering.
art.PAINT["enamel"]=[(2,"0d1418"),(96,"111e21"),(97,"19292a"),
                     (98,"253c3a"),(99,"39534d"),(100,"57726a")]
art.SWATCH.update({"h":(73,"68413e"),"T":(75,"995b50"),
                   "U":(77,"c58972"),"V":(54,"96733b"),"W":(55,"c4a35c"),
                   "X":(36,"e5c885"),"N":(3,"101a24"),"I":(17,"384a50")})

def reflect(g):
    v=Grid(g.w,g.h)
    v.rows=[r[::-1] for r in g.rows]
    return v

def twin(g,y,s):
    assert len(s)*2==g.w,(y,s,g.w)
    g.line(0,y,s+s[::-1])

def band(g,y,x,r,unit):
    g.line(x,y,(unit*g.w)[:g.w-x-r])

def arch(g,x,up=True):
    if up:
        g.stamp(x-4,1,"   474   "," 34   43 ","2       3"," 32   43 ","   242   ")
    else:
        g.line(x-3,5,"2453532")
    g.line(x-2,6,"h323h")

def poles(v):
    if not v.poles:return []
    if v.body in ("gg","motor"):return [5,26]
    if v.body=="hood":return [5,22]
    if v.id==6:return [6,25]
    if v.id==11:return [5,18]
    if v.id==33:return [7,24]
    if v.id in (18,19,21):return [5,18]
    if v.id in (20,24,29):return [4,4*v.length-5]
    return v.poles

def gear(g,pairs=(),drivers=(),rod=False):
    # Axle boxes and shoes. Small leading trucks are recessed below the sill.
    band(g,15,0,0,"1222")
    band(g,16,1,1,".101")
    for x in pairs:
        g.stamp(x-1,15,"232","354","010")
    for x in drivers:
        g.stamp(x-1,15,"363","415","131")
    if rod:
        for a,b in rod:
            g.line(a,16,"7"+"5"*(b-a-1)+"8")
    g.line(0,15,"1")
    g.line(g.w-1,15,"2")

def streamlined(v):
    w=v.length*4
    g=Grid(w,18)
    # F406591. The cab windows sit just inside the first and last drivers.
    if v.body in ("gg","motor"):
        twin(g,5,"..........455554")
        for j,row in enumerate((
            ".........4565554",
            "..3444443efeeeef",
            ".5eeddddfkNdc54d",
            ".dXWccccdljbd32d",
            ".ccbbcccdbbcd34r",
            ".dgWWWWWWXWWWWWV",
            ".Wcbcccccbccbccb",
            "WbbVWbbbbbVWVWVW",
            "2abbbbbbacababab",
        ),6):twin(g,j,row)
        if "rivets" in v.tags:
            twin(g,7,"..hTTTTT4edeeedf")
            twin(g,10,".cbdccbdcbacb34r")
            twin(g,12,".WbbVVVVVVVVVVVV")
        if "broad" in v.tags:
            twin(g,9,".dWVc434dljbd32r")
            twin(g,10,".cbcb323cbcbd34r")
            twin(g,11,".dWWXXXXXXXXXXXX")
            twin(g,12,".WVVWWWWWWWWWWWW")
            twin(g,13,"WbbXXbcbcbccbbbc")
        if "red" in v.tags:
            twin(g,7,"..4eeedddfeeeeed")
            twin(g,13,"WbbGXbbbcbWGWGWG")
        if v.body=="motor":
            twin(g,9,".dWcccccdljbd32d")
            twin(g,11,".deeeccccccccccc")
            twin(g,12,".gGGGGHHHHGGgggg")
            twin(g,13,"WbbbcccccccVVWVV")
        g.line(14,9,"dRRd")
        g.line(15,10,"rr")
        gear(g,[2,5,26,29],[8,11,14,17,20,23])
        for x in (11,20):
            g.stamp(x,12,"a","4","2","4")
        g.line(15,15,"01")
        g.line(15,16,"..")
    else:
        cab={20:6,24:7,29:8}[v.id]
        for y,c in enumerate(("4655","edeee","dddc","cccd","cbbc","cccc","bcbb","bbbb","abaa"),6):
            edge=cab+1 if y==6 else cab if y==7 else 2 if y==8 else 1 if y<13 else 0
            band(g,y,edge,edge,c)
        band(g,11,2,2,"WWWWV" if v.id!=29 else "VVV")
        for x in (cab,w-cab-3):g.stamp(x,7,"5fe","nib","klc","bc3")
        for x in (1,w-5):
            g.stamp(x,8,"4fed","dWVc","bccb")
        g.line(1,12,"W");g.line(w-2,12,"W")
        g.line(w//2-3,13,"VWVWVW")
        g.stamp(w//2-2,8,"4434","3RR3","crrc")
        if v.id==20:
            # 4780 has a taller center than the boxcabs and short, unstriped hoods.
            for y,half in enumerate(("........4555",".......5eddd","..34445enndc",
                                     ".4eddddkjkdc",".dc434cbblbr",".bccccbbbbbr",
                                     ".bbVWbVWWVWW","2abbbbbabbbb","1abbbbbaba11"),5):
                twin(g,y,half)
            gear(g,[2,5,18,21],[8,12,16])
        if v.id==24:
            gear(g,[2,5,22,25],[8,12,15,19])
            band(g,7,8,8,"hTTT")
        if v.id==29:
            gear(g,[2,5,22,25],[8,11,16,19])
            g.line(10,5,"23343332")
            g.line(13,16,"..")
    g.line(1,10,"L");g.line(w-2,10,"r")
    for x in poles(v):
        arch(g,x,x==poles(v)[-1])
        if v.id==20 and x==4:g.line(7,5,".")
        # Extend both insulators down to the lower bonnet roof.
        if v.id in (24,29):g.line(x-1,7,"323")
    return g

def switcher(v):
    g=Grid(4*v.length,18)
    for x in range(0,g.w,12):
        g.stamp(x,6,"..34444443..",".hTUUUTTUTT.",".feeeedeeed.",
                    ".knbjbRbjik.",".ljckrWrkjl.",".cdcccccccd.",
                    "WbcVWWWWVcbW","VabbbbbbbbaV","W1a2a11a2a1W")
    gear(g,[],[j+x for x in range(0,g.w,12) for j in (2,5,9)])
    for x in poles(v):arch(g,x,True)
    g.line(0,10,"L")
    return g

def box(v):
    w=4*v.length
    g=Grid(w,18)
    for y,c in enumerate(("4544","5656","efee","cdcd","ccbc","cccc","bccb","bbcb","abba"),6):
        edge=3 if y==6 else 2 if y==7 else 1
        band(g,y,edge,edge,c)
    band(g,7,2,2,"hTTUTh" if v.id!=33 else "34554")
    for x in (1,w-5):g.stamp(x,8,"dfee","dnik","cjkl","bcbc","acbc")
    for x in range(6,w-6,4):
        g.stamp(x,9,"3I3","c4c","cbc")
    band(g,13,w//2-4,w//2-4,"VWWV")
    g.line(0,11,"L");g.line(w-1,11,"r")
    g.line(0,14,"22");g.line(w-2,14,"22")
    if "trial" in v.tags:band(g,6,4,4,"3hTTh3")
    if "tall" in v.tags:band(g,5,5,5,"3432")
    if "vents" in v.tags or "slats" in v.tags:
        for x in range(5,w-7,5):g.stamp(x,9,"3232","4343","2323","bcbc")
    if "slats" in v.tags:band(g,6,6,6,"5331")
    if v.id in (1,2,3):
        gear(g,[2,6,13,17] if v.id!=3 else [2,5],[] if v.id!=3 else [11,16],
             [(11,16)] if v.id==3 else None)
        if v.id==1:
            g.stamp(5,8,"cdddddddde","kcncncncnc","lckckckckd")
            g.line(5,5,".454..454.")
        if v.id==3:
            g.stamp(0,6,"......","......",".....4","...465",".5edee","Ledccb")
            g.stamp(6,8,"eddd","dnin","ekjl","dccc")
    elif v.body=="pair":
        gear(g,[2,29] if v.id==6 else [2,5,26,29],
             [5,9,13,18,22,26] if v.id==6 else [8,13,18,23],
             [(5 if v.id==6 else 8,13),(18,26 if v.id==6 else 23)])
        for x in (0,16):
            g.stamp(x+4,9,"icncncnc","jckcjckc","bcbbbcbb")
            g.line(x+4,13,"VWVWVWWV")
        if v.id==4:band(g,8,2,2,"dhhh")
        if v.id==6:
            band(g,5,4,4,"35331")
            for x in (7,18):g.stamp(x,9,"2323232","5454545","3232323")
        g.stamp(15,6,"..","23","12","12","01","01","12","12","12","11","..")
    elif "rods" in v.tags:
        gear(g,[2,21],[6,10,13,17],[(6,10),(13,17)])
        g.stamp(9,9,"cbddbc","iknnki","ccddcc","a1aa1a")
        if v.id==10:band(g,9,6,6,"323223")
    elif "light" in v.tags:
        gear(g,[2,5,18,21],[9,14])
        g.line(11,16,"..")
        g.stamp(11,9,"rR","rr")
    elif "heavy" in v.tags:
        gear(g,[2,21],[6,10,13,17])
        band(g,5,6,6,"24323")
        for x in (6,16):g.stamp(x,9,"ii","kk")
    elif "pacific" in v.tags:
        gear(g,[2,5,18,21],[8,12,15])
        for x in (6,11,16):g.stamp(x,9,"in","kj","23")
        if "traction" in v.tags:
            # 4702 had paired banks of grilles and powered outer trucks.
            for y,half in enumerate((".56666555555",".ddeeedeeded",".klNncnccnic",
                                     ".ljNncncckjr",".cbccccccccr",".cbNaNaNVWWV",
                                     ".bbabababbbb",".22233221122"),7):twin(g,y,half)
            g.line(10,5,"3443")
            g.line(0,10,"L")
            gear(g,[2,5,18,21],[8,12,16])
        else:
            g.line(4,12,"WW");g.line(w-6,12,"WW")
    elif v.id==33:
        gear(g,[2,29],[6,10,13,18,21,25])
        for x in (0,29):g.stamp(x,6,"...","...","...","...","...","2e5","ccd","Wbc")
        for x in (3,26):g.stamp(x,8,"de3","nni","klk")
        g.stamp(12,5,"..3443..","32122123","5d4dd4d5")
        g.line(15,16,"..")
    else:raise AssertionError(v)
    for x in poles(v):arch(g,x,x==poles(v)[-1])
    return g

def freight(v):
    w=v.length*4
    g=Grid(w,18)
    for j,c in enumerate(("3344","5665","eddd","cccc","bccc","bbbb","ccbb","cbbc","1211"),6):
        a=2 if j==6 else 1
        band(g,j,a,a,c)
    for x in range(8,w-3,4):g.stamp(x,8,"333","454","121","343","232")
    if v.body=="hood":
        g.stamp(0,6,"..5434.4545",".4fe3eeeeee","Wccdbnikjic","Vbccdkllkjc","Wcccdbccbbc","WcccdXWWXdc")
        g.stamp(11,8,"c3ddcc4ccc4d","b2cbcc3cbc3b","b4cbcc4cbc4b")
        band(g,11,11,2,"4544")
        for x in (1,11,15,19,23,26):g.stamp(x,11,"W","I","I","V")
        g.line(1,14,"343"+"2324"*5+"343")
        if v.id==35:g.stamp(13,6,"344545342","566654553","222323222")
        gear(g,[],[2,5,8,19,22,25])
        g.line(10,15,"12344321");g.line(10,16,"..1232..")
    else:
        g.stamp(0,7,".556543","5eeeddd","dnikndc","ckljkdc","bbccbbc","VWbbcbc","bcgWWVW")
        g.line(w-2,8,"42")
        g.line(w//2-2,13,"VWWV")
        if v.id==30:gear(g,[3,7,16,20])
        elif v.id==31:gear(g,[2,6,11,16,21,25])
        else:gear(g,[],[2,6,9,18,21,25])
        if v.id==31:g.line(11,14,"244442")
        if v.id==32:g.line(10,16,"..0110..")
        if v.id==30:g.stamp(6,12,"gVgVgVgggg","bbcddccbcb")
    g.line(0,9,"L")
    g.line(w-2,11,"r")
    for x in poles(v):arch(g,x,x==poles(v)[-1])
    return g

def profile(v):
    if v.body in ("gg","motor","stream"):return streamlined(v)
    if v.id in (11,12,13):return switcher(v)
    if v.id in (30,31,32,34,35):return freight(v)
    if v.id==36:
        g=Grid(12,18)
        g.stamp(0,7,"...34453....","..5feeeed...","..dkninjc...","..dkjkklb.44",
                    "W5dcddccceef","LdbbVWbbcdcc","WbccccccbccW","232343232322")
        gear(g,[2,8])
        return g
    return box(v)

def front(v,lit):
    if v.body in ("gg","motor","stream"):
        face=["2kdeefj3","bjeefedc","acdddedb","bdcdddbc","bWccbcWc","1bWrrWc1","2acWWcb2","131aa131","01022010"]
        if "broad" in v.tags:face[5:7]=["1WWrrWW1","2bWWWWb2"]
        if v.id==20:face[4:6]=["bVdWVWdc","1bbrrbc1"]
        if lit:face[2]="acdLYedb"
    elif v.body=="hood":
        face=[".34ee43.","2kbWWbj3","3jcccck4","VccrrccW","IcbbbbcI","VaaccabW","12133121","32100123","01011010"]
        if lit:face[1]="2kbLYbj3"
    elif v.body=="shop":
        face=[".345554.",".dnkncd.",".eklkkd.","3dcddcc3","WdbccbcW","VccccccV","13222231","24500542","11011011"]
        if lit:face[3]="3dcLYcc3"
    else:
        face=["3ddefed4","dnnccnnd","dkjbbjke","bcdrrdcb","bcdccdcc","VbdbbdcW","21a33a12","34200243","01011010"]
        if v.body=="rect":face[1:4]=["dnnnbnnd","dkljjkjd","cddcccdc"]
        if v.id in (11,12,13):face[0]="3ThUUTT3"
        if v.id==33:face[1:4]=["dnn44nnd","djl33kjd","2cedddc3"]
        if lit:face[0]=face[0][:3]+"LY"+face[0][5:]
    return face

def cap(v,u):
    e=min(u,2*v.length-u-1)
    if v.body in ("gg","motor","stream"):
        if e==0:return "2cefffed"
        if e<=3:return "2defefec" if e!=2 else "3ef343fd"
        if e==4:return "3nkffki3"
        if "rivets" in v.tags:return "3dhTTed3"
        return "3e5665ec" if e!=6 else "3d4224dc"
    if v.body=="shop":return "4deeffe3" if e==2 else "dbdddedc"
    if v.body=="hood":return "3fefffe4" if u in (2,3,4) else "24356532"
    if v.body=="pair" and u in (v.length-1,v.length):return "12122121"
    if v.body=="rect":return "35666554" if u%3 else "34322344"
    if v.id==33:return "3d5454ec"
    if "tall" in v.tags or "heavy" in v.tags:return "3h4554h3"
    if v.id==21:return "3d4554d3" if u%4 else "3d4234d3"
    if v.id in (4,6,7,8,9,10,18,19):return "3hTTUUh3" if u%4 else "3h4234h3"
    return "3hTUUTh3" if u%4 else "3hTTTTh3"

def end(v,lit):
    n=v.length*2
    g=Grid(8,n+12)
    for i in range(n):
        u=n-i-1 if lit else i
        row=cap(v,u)
        if i==0:row=".."+row[2:6]+".."
        elif i==1:row="."+row[1:7]+"."
        if v.body in ("gg","motor","stream") and i<4:row="."+row[1:7]+"."
        g.line(0,4+i,row)
    g.stamp(0,n+3,*front(v,lit))
    for x in sorted(poles(v),reverse=lit):
        y=4+(n-1-x//2 if lit else x//2)
        g.stamp(1,y,"2h34h2","245342")
        if x==poles(v)[-1] or v.id==11:
            g.stamp(0,y-4," 356654 "," 3 4  2 ","3  2 4 3"," 3 4  2 ","  3432  ")
    return g

def diagonal(v,right,lit,side):
    n=v.length*2
    g=Grid(n+6,n//2+15)
    stream=v.body in ("stream","gg","motor")
    for i in range(n):
        u=n-i-1 if lit else i
        e=min(u,n-1-u)
        roof=cap(v,u)
        dip=int(stream and e<4)
        if v.body=="shop" and u not in (2,3):dip=1
        for dx in range(7):
            g.line(i+dx,7+(i+dx)//2-dx+dip,roof[dx])
        for y in range(9+dip,18):
            a,b=side.rows[y][u*2:u*2+2]
            c=(a,b)[u%2]
            if y<=14 and c==".":c="b"
            if y<=11:
                for ch in "LkjiWn":
                    if ch in (a,b):c=ch;break
            if y==16 and "7" in (a,b):c="6"
            if y==17 and e in (1,2):c="1"
            g.line(i,7+i//2+y-9,c)
    # Bridge the inside of the roof where the longitudinal height changes.
    for x in range(1,n+5):
        active=[y for y in range(g.h) if g.rows[y][x]!="."]
        if active:
            for y in range(active[0],active[-1]-1):
                if g.rows[y][x]==".":g.line(x,y,"d")
    f=front(v,lit)
    for j,col in enumerate([7,6,4,3,1,0]):
        for h,s in enumerate(f):
            if s[col]!=".":g.line(n+j,6+n//2-j//2+h,s[col])
    if stream:
        # Long hoods and recessed windscreen, with a stripe that turns down to the pilot.
        z=n//2
        g.stamp(n-5,z+1,"   4567 ","  5feejk","  eefn4 "," ckjdfee"," dikcdefe"," ccbbcded","WWWVWWWdc")
        g.stamp(n-1,z+5,"   5ee ","  cffed"," ddeeec"," bcddcc"," cdbbcc","WWbccWc","bcWrrcb","1bcWWb1","2130123","010101 ")
        if lit:g.line(n+2,z+8,"LY")
        if v.id==28:g.line(n-3,z+8,"XXW")
        if v.id==25:g.line(n-5,z+2,"hTh")
    if v.body=="pair":g.stamp(n//2-1,7+n//4,*"23121310")
    for x in sorted(poles(v),reverse=lit):
        u=n-1-x//2 if lit else x//2
        y=5+u//2
        g.stamp(u+1,y,"  43"," 3h43")
        if x==poles(v)[-1] or v.id==11:
            g.stamp(u,y-4,"  365"," 3   2","3     2"," 3   2","  343")
    if not right:
        g.flip()
        shade=dict(zip("fedWX765","edcVW654"))
        for y,row in enumerate(g.rows):
            for i in range(6,g.w):
                if y>=7+(g.w-1-i)//2:row[i]=shade.get(row[i],row[i])
    return g

def views(v):
    side=profile(v)
    return [end(v,False),diagonal(v,False,False,side),reflect(side),
            diagonal(v,True,True,side),end(v,True),diagonal(v,False,True,side),
            side,diagonal(v,True,False,side)]
