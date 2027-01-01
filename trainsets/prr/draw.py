"""Original PRR sprite drawings. Work on the native lattice, in screen directions."""
import sys
from stock import ROOT
sys.path.insert(0,str(ROOT.parents[1]/"shared"))
import art
from art import Grid

# Extended colours used for lettering, enamel, dull rods and reflected sky.
art.SWATCH.update({"u":(122,"603629"),"v":(124,"a25d38"),"z":(37,"d9995b"),
                   "x":(34,"674f34"),"p":(131,"4c4d67"),"q":(133,"8f93ae"),
                   "m":(38,"d4b679"),"o":(29,"999049"),"t":(45,"c6634b")})

import electrics

def rep(s,n):
    return (s*(n//len(s)+1))[:n]

def bar(a,y,left,middle,right):
    a.line(0,y,left+rep(middle,a.w-len(left)-len(right))+right)

def side_pan(a,x,raised):
    if raised:
        a.stamp(x-3,1,"  353  "," 3   2 ","3     2"," 2   4 ","  353  ")
    else:
        a.stamp(x-3,4,"  434  "," 25342 ")
    a.line(x-2,6,"32423")

def face(v,front,lit):
    """Visible face, looking down the track. Each row includes both shoulders."""
    b,d=v.body,v.tags
    lamp=front and lit=="lead" and v.hp
    markers=not front and lit=="tail" and (v.motorcar or "tail" in d)
    if markers and "tail" in d:
        rows=["67999986","5dHGGHdf","cnniinnc","djkklkjd","edddddde",
              "57dGGd75","35744753","34200243","01211210"]
    elif "singleend" in d and not front:
        rows=["56899875","4dHGGHd4","3c4004c3","3j4jj4j3","3d4004d3",
              "58433485","45122154","25200252","01011010"]
    elif b in ("silver","metro") or "stainless" in d:
        rows=["58999985","4jj44jj4","3nn43nn3","6kl65lk6","7d6786d7",
              "48955984","57544575","24200242","01011010"]
        if b=="metro":rows[1:6]=["3nnnnnn3","4jikkij4","7deGGed7","6dccdcd6","58544585"]
    elif b=="wood":
        rows=["34566543","cggddggc","dnjccjnd","cklbbklc","bcbdcbcb",
              "ggdgddgg","31311313","25400452","01011010"]
        if "open" in d:rows[4:7]=["4c4dc4c4","55555555","13233231"]
        if "wide" in d:rows[2:5]=["dnb33bnd","djbjjbjd","dcb22bcd"]
    elif b=="owl":
        rows=["35566553","cddeeddc","enb33bne","cjk44kjc","dbd33dbd",
              "ccdccdcc","bbbggbbb","24200242","01011010"]
    elif b=="tube":
        rows=["35666653","dcdeeecd","dnn3cinc","dkj3ckjd","ccd33dcc",
              "cddeeddc","2bcggcb2","23200232","01011010"]
    elif b in ("bud","low","aux"):
        rows=["56899875","4dHGGHd4","3c4004c3","3j4jj4j3","3d4004d3",
              "58433485","45122154","25200252","01011010"]
    else:
        rows=["35566553","4cd33dc4","db2002bd","dc3ji3cd","cd3013dc",
              "bc3003cb","2b4114b2","24200242","01011010"]
    if lamp:
        i=3 if b=='stream' else (1 if b=="hood" else 0)
        rows[i]=rows[i][:3]+"LY"+rows[i][5:]
    if markers:rows[4]="R"+rows[4][1:-1]+"R"
    assert all(len(r)==8 for r in rows)
    return rows

def roof(v,u):
    b,d=v.body,v.tags
    if b=="low":return "46888864"
    if b=="smooth":return "45688754" if u not in (4,5,10) else "35655643"
    if b=="balloon":return "34677643" if u not in (3,4,10) else "34355343"
    if b=="wood" and "early" in d:return "35777753" if u%3 else "34655643"
    if b=="wood" and "heat" in d and u in (2,9):return "33422433"
    if b in ("high","pull","wood") or (b=="owl" and "modern" not in d):
        if ("ice" in d and u in (3,4,11,12)):return "34454443"
        return "35266264" if u%3 else "35255264"
    if b in ("bud","silver","metro","aux") or "stainless" in d:
        if u in (3,4,10) and b!="low":return "45745574"
        return "56899865"
    return "45677654" if u not in (3,4,11) else "34544553"

def end(v,front,lit):
    n=v.length*2
    a=Grid(8,n+12)
    for i in range(n):
        u=n-i-1 if front else i
        row=roof(v,u)
        if i==0:row=".."+row[2:6]+".."
        if i==1:row="."+row[1:7]+"."
        a.line(0,4+i,row)
    a.stamp(0,n+3,*face(v,front,lit))
    for x in sorted(v.poles,reverse=front):
        y=4+(n-1-x//2 if front else x//2)
        a.stamp(1,y," 4534 ","142353")
        if x==v.poles[-1]:
            a.stamp(0,y-4," 345554 "," 3 4  2 ","4  3 4 3"," 3  3 3 ","  3432  ")
    return a

def diagonal(v,right,front,lit,side):
    n=2*v.length
    a=Grid(n+6,n//2+15)
    for i in range(n):
        # The far end is painted first. Preserve window pairs in the compressed view.
        u=n-1-i if front else i
        c=2*u
        offset=int(v.body=="low")
        cap=roof(v,u)
        for dx in range(7):
            a.line(i+dx,7+(i+dx)//2-dx+offset,cap[dx])
        for y in range(9+offset,18):
            pair=side.rows[y][c:c+2]
            ch=pair[u%2]
            if y in (10,11):
                g=next((s for s in pair if s in "nikljyY"),None)
                if g and u%2:ch=g
                elif not u%2 and g:ch='d' if v.body not in ('silver','metro') else '4'
            if y==17 and u in (1,n-2):ch='0'
            if y==16 and u in (2,n-3):ch='4'
            if ch=="." and y<16:ch='b'
            a.line(i,7+i//2+y-9,ch)
    # Draw the near end in its own perspective, including the cab lights.
    f=face(v,front,lit)
    for j in range(6):
        x=n+j
        start=6+n//2-j//2
        col=[7,6,4,3,1,0][j]
        for h,s in enumerate(f):
            a.line(x,start+h,s[col])
    if "tail" in v.tags and lit and not front:
        a.stamp(n,n//2+7,"Gdde4","niinn","jkllkd","RddedR")
    for x in sorted(v.poles,reverse=front):
        u=n-1-x//2 if front else x//2
        y=5+u//2
        a.stamp(u+1,y,"  43"," 3423")
        if x==v.poles[-1]:
            a.stamp(u,y-4,"  354"," 3   2","3     2"," 3   2","  243")
    if not right:
        a.flip()
        shade=dict(zip("fedG98765","edcg87654"))
        for y,row in enumerate(a.rows):
            for i in range(6,a.w):
                if y>=7+(a.w-1-i)//2:row[i]=shade.get(row[i],row[i])
    return a

def sprites(v,lit=None):
    if v.id<40:return electrics.views(v)
    if v.keystone:
        if v.body=="motor":return electrics.views(v)
        kind="chair" if v.body=="lounge" and lit is False else v.body
        return art.views(kind)
    if lit is None:lit="tail" if "tail" in v.tags else "lead"
    west=coach(v,lit)
    east=Grid(west.w,18)
    east.rows=[r[::-1] for r in west.rows]
    return [end(v,False,lit),diagonal(v,False,False,lit,west),east,
            diagonal(v,True,True,lit,west),end(v,True,lit),
            diagonal(v,False,True,lit,west),west,diagonal(v,True,False,lit,west)]

def coach(v,lit):
    w=v.length*4
    a=Grid(w,18)
    b,d=v.body,v.tags
    stainless=b in ("silver","metro","bud","low","aux") or "stainless" in d
    high=b in ("wood","high","pull") or b=="owl" and "modern" not in d
    for y,(left,s,right) in enumerate([
        ("..3","44454","3.."),(".46","66566","64."),("47","89999","74"),
        ("3d","dddde","d3"),("3c","c","c3"),("3d","d","d3"),("3d","d","d3"),
        ("3c","ccdcc","c3"),("2c","ccb","c2"),("2b","b","b2"),("12","33221","21"),("..","10100","..")],6):
        bar(a,y,left,s,right)
    if stainless:
        bar(a,7,".46","77877","64.")
        bar(a,8,"36","999899","63")
        bar(a,13,"46","9989","64")
        bar(a,14,"34","6676","43")
        bar(a,15,"23","87888","32")
    else:
        bar(a,6,"..","2333","..")
        bar(a,7,".3","5444","3.")
        bar(a,8,"35","66656","53")
        bar(a,9,"3c","dddd","c3")
        bar(a,14,"2c","dcccd","c2")
    if high:
        bar(a,5,"...","34444","...")
        bar(a,6,"..4","6766","4..")
        bar(a,7,".32","n3n3","23.")
        bar(a,8,"35","5454","53")
    if "ice" in d or b=="balloon":
        a.line(3,6,"243542")
        a.line(w-9,6,"235432")
        if b=="balloon":bar(a,5,"...","54555","...")
    if b=="wood":
        bar(a,13,"2c","cd","c2")
        bar(a,14,"2c","bc","c2")
        bar(a,15,"1g","gg","g1")
    if b in ("bud","smooth","arch","balloon"):
        a.line(5,6,"22342")
        a.line(w-10,6,"23423")
    if b=="smooth":
        bar(a,7,".4","56666","4.")
        bar(a,8,"46","77877","64")
        bar(a,15,"2","g","2")
    if b in ("metro","silver"):
        bar(a,9,"35","87888","53")
        bar(a,10,"3","343434","3")
        bar(a,11,"3","545454","3")
        bar(a,12,"35","6666","53")
        for x in (5,13):a.stamp(x,6,"123321","465654","667766")
        if b=="metro":
            bar(a,12,"2","d","2")
            a.line(8,12,"HHgggg")
        if "stl" in d:bar(a,9,"3","deedd","3")
        if "test" in d:bar(a,12,"4","G","4")
    if b=="low":
        for y in (6,7):a.line(0,y,"."*w)
        bar(a,8,".45","67676","54.")
        bar(a,9,"58","999","85")
        bar(a,16,"22","444455","22")
    if b=="tube":
        bar(a,6,"..","34444","..")
        bar(a,7,".4","666676","4.")
        if "modern" in d:bar(a,8,"35","454","53")
    modern=b in ("bud","smooth","balloon","low","metro","silver") or d.intersection(("picture","modern","lux","club","congress"))
    start=4
    if "combine" in d:start=w//3+2
    if "double" in d:start=w//2+2
    if "postal" in d:start=2*w//3 if "mail" not in d else w
    if "baggage" in d:start=w
    if "snack" in d:start=10
    if "blind" in d:start+=2
    if "dense" in d:modern=False
    pitch=4 if "lux" in d or "club" in d else (3 if modern else 2)
    stop=w-(2 if 'one' in d else 4)
    if "snack" in d:a.stamp(4,10,"nncn","jkdj","ccdc")
    for j,x in enumerate(range(start,stop,pitch)):
        if 'split' in d and abs(w//2-x)<2:continue
        size=min(pitch-1,stop-x)
        glass=("klj" if b in ("metro","silver") else "kjk")
        if j in (1,6) and b not in ("silver","metro","owl"):glass="yYw"
        if "modern" in d and b=="high":glass="jkj"
        a.stamp(x,10,"nin"[:size],glass[:size])
        if b in ("wood","high","pull"):a.line(x,12,"b"*size)
    if b not in ("silver","metro","low","tube"):
        a.line(w//2-3,9, "gmggmg" if 'congress' not in d else "GHHHHG")
    if b=="pull":bar(a,14,"2","ggggg","2")
    if "dense" in d:
        bar(a,10,"3anc","ninc","cna3")
        bar(a,11,"4bkc","kjkd","ckb4")
        if "split" in d:a.stamp(w//2-1,10,"ccc","ddd")
        if v.code.startswith("PUW"):
            a.stamp(3,10,"nincnincnincnincnincnincni","jkjckjkckjlckjkcljkckjkckj")
            bar(a,14,"2","cdccd","2")
            if "split" in d:a.stamp(w//2-1,10,"nn","yk")
    if "club" in d:
        a.line(w//2-2,13,"HggH" if not stainless else "5785")
        if "snack" not in d:a.stamp(5,10,"ini","jkj")
    if v.code=="P76":
        a.stamp(7,6,"234354332343543323","3n33n3333n3333n333")
    if "walk" in d:
        a.stamp(w-8,10,"cccc","dcdk")
        a.line(5,7,"343434")
    if "bucket" in d:
        a.stamp(4,10,"icncncncicncncncicncncnc","jdkdYdkdjdkdYdkdjdkdYdkd")
    if "skirt" in d:bar(a,15,"1","dcccd","1")
    if "modern" in d and b=="bud":bar(a,12,"4","mmmbbbb","4")
    if "congress" in d:bar(a,12,"3","gggg","3")
    for x in (1,w-3):
        if x>1 and "one" in d:continue
        a.stamp(x,9,*(("65","3n","4k","67","58","47","46") if stainless else
                     ("bc","an","bj","bc","bc","bd","ab")))
    if b=="tube":a.stamp(w//2-1,9,"33","ni","jk","44","45","35","24")
    if "singleend" in d:a.stamp(w-4,9,"6454","4323","5443","4884","5554","4774","4553")
    if d.intersection(("combine","double","baggage","postal")):
        for x in ([3,w-8] if "baggage" in d else [4]):
            a.stamp(x,10,*(("43454","4jk54","48754","47754","48754","26553") if stainless else
                         ("ababa","bjkja","bcdca","bcbca","bcbca","aabaa")))
        if 'postal' in d:
            a.stamp(10,10,"ncn","kdj","bcb","ggg")
            if "mail" in d:a.stamp(w-9,10,"ababa","bjcja","accca","abcca","abbca","aabaa")
    if "heavy" in d:a.stamp(w-8,9,"1212","3434","1212")
    if "vents" in d:a.line(5,6,"2132321")
    if "slats" in d:a.stamp(w-9,6,"23332","45554")
    if b=="owl" and v.motorcar:
        a.stamp(0,9,"Y","e","c")
        a.stamp(6,5,"2444","3553")
    if b=="owl" and "trailer" in d:a.line(w//2-1,13,"gHg")
    if b=="wood":
        if "early" in d:
            bar(a,7,".4","5666","4.")
            bar(a,9,".c","g","c.")
            bar(a,13,"2","cd","2")
            a.line(0,5,"."*w)
            if "low" in d:a.line(0,6,"."*w)
        if "open" in d:
            for x in (0,w-1):a.stamp(x,9,".",".",".",".","4","3","2")
            for x in (1,w-2):a.stamp(x,9,"4","c","a","b","3","2","1")
        if "vest" in d:
            a.stamp(0,9,"3cb","3an","3bj","3cb","3db","3cb","211")
            a.stamp(w-3,9,"bc3","na3","jb3","bc3","bd3","bc3","112")
        if "wide" in d:
            a.stamp(0,9,"3ccb","3nnb","3jkb","3ccb","3dcb","3cbb","2311")
            a.stamp(w-4,9,"bcc3","bnn3","bkj3","bcc3","bcd3","bbc3","1132")
        if "trim" in d:bar(a,12,".ac","gmg","ca.")
        if "heat" in d:a.stamp(4,4,"31","45")
    if w>=22:
        a.line(8,17,rep("..0110.00.01..",w-16))
        a.line(8,16,rep("11344311213321",w-16))
    for x in (2,w-8):a.stamp(x,16,"254562","020010")
    if "steps" in d:
        a.stamp(0,15,"353","23.","12.")
        a.stamp(w-3,15,"353",".32",".21")
    if "inn" in d:
        a.stamp(w-8,10,"nnncnnc3","klkdkjc3","ddggddc3")
        a.line(3,8,"545778")
    if "rebuild" in d:a.stamp(3,9,"dgggd","ccccn","ddddk")
    if "flute" in d:
        bar(a,9,"35","777878","53")
        bar(a,12,"46","8788","64")
        a.line(12,9,"cggggggc")
    if "pioneer" in d:
        bar(a,9,"36","5666","63")
        a.line(13,6,"454555")
    if "bud" in d:a.line(16,9,"dggd")
    if "tail" in d and lit:
        a.stamp(w-4,6,"3...","65..","765.","eed4","nnnn","jklj","eedc","gGGR","8763","552.","31..","1...")
        if not stainless:a.stamp(w-4,14,"ccb3","bb2.")
    if v.motorcar:
        if b=="owl":
            # MP54 roof transformer rack and a small keystone on trailer motors.
            a.stamp(5,5,"345242","465343")
            a.line(w-8,7,"3h3h3")
            if "heavy" in d:a.stamp(7,12,"W","r")
        if b=="tube":
            a.line(3,6,"334343")
            a.stamp(3,14,"VWWV" if not stainless else "7857")
        if b in ("silver","metro"):
            a.stamp(4,6,"35323254","56744565")
            a.line(10,14,"4355545543")
            a.line(15,9,"4rr5" if "stl" in d else "3gWg3")
        for x in (2,w-8):a.stamp(x,16,"352253","010010")
        a.line(w//2-3,16,"123431")
        if b=="metro" and lit=="lead":a.stamp(0,8,".5","3n","4i","k5","dG","4c")
        if b=="metro" and lit=="tail":a.stamp(w-2,8,"5.","n3","i4","5k","Gd","c4")
        a.line(0,11,"L" if lit=="lead" else "4")
        if lit!="lead":a.line(0,9,"4")
        if lit=="tail":a.line(w-1,12,"R")
    for x in v.poles:electrics.arch(a,x,True)
    return a
