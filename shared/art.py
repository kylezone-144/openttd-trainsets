"""The Keystone Limited. Each character is one normal-zoom pixel."""
from PIL import Image
from nml.palette import raw_palette_data

# Hand-picked DOS indices for the fallback. The RGBA set keeps cooler steel,
# warmer lights and a finer paint ramp at exactly the same resolution.
SWATCH = {
    ".": (0, "000000"), "0": (1, "15171c"), "1": (2, "22252b"),
    "2": (3, "30343d"), "3": (16, "39434e"), "4": (17, "525d68"),
    "5": (18, "687583"), "6": (19, "84919d"), "7": (20, "a0acb4"),
    "8": (22, "bcc7ca"), "9": (23, "d7dedb"), "*": (15, "f6f3e1"),
    "n": (128, "172939"), "i": (154, "223f52"), "j": (156, "385b70"),
    "k": (158, "6091a3"), "l": (160, "a2d3dd"), "s": (211, "d1ebec"),
    "w": (37, "a87647"), "y": (196, "e4aa54"), "Y": (39, "ffdc92"),
    "L": (69, "fff9c9"), "r": (180, "6c201f"), "R": (165, "f33726"),
    "g": (56, "956629"), "G": (195, "e7ad4a"), "H": (197, "ffdb86"),
}
PAINT = {
    "brunswick": [(2,"112022"),(96,"122f2a"),(97,"1c473a"),
                  (98,"295e4b"),(99,"40775e"),(100,"67927a")],
    "tuscan": [(70,"2d141a"),(40,"4a191d"),(41,"702529"),
               (42,"903537"),(43,"b34b42"),(44,"d4785e")],
}
# Classic eight-direction full length layout with headroom for roof hardware.
# width, height, x offset, y offset. Values are shared by the NML and proofs.
BOXES = [(8,28,-3,-20), (22,23,-13,-16), (32,18,-14,-14), (22,23,-5,-15)] * 2
KINDS = ("motor", "chair", "dome", "lounge")


class Grid:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.rows = [list("." * w) for _ in range(h)]

    def line(self, x, y, chars):
        assert 0 <= x <= x + len(chars) <= self.w and 0 <= y < self.h, (x,y,chars)
        self.rows[y][x:x+len(chars)] = list(chars)

    def stamp(self, x, y, *lines):
        for j, row in enumerate(lines):
            for i, c in enumerate(row):
                if c != " ":
                    self.line(x+i, y+j, c)

    def flip(self):
        self.rows = [r[::-1] for r in self.rows]

    def image(self, paint="brunswick", indexed=False):
        swatch = dict(SWATCH, **dict(zip("abcdef", PAINT[paint])))
        im = Image.new("P" if indexed else "RGBA", (self.w, self.h))
        if indexed:
            im.putpalette(raw_palette_data[0])
        for y, row in enumerate(self.rows):
            for x, key in enumerate(row):
                index, colour = swatch[key]
                if indexed:
                    im.putpixel((x,y), index)
                elif index:
                    im.putpixel((x,y), (*bytes.fromhex(colour),255))
        return im


def profile(kind, east):
    # Left-facing master. Use distinct faces for a single entrance vestibule
    # and for the round-ended lounge. Only the hardware changes ends on the GG.
    a = Grid(32,18)
    if kind == "motor":
        # The paired cabs sit back from the pilots. The two 3-axle driving
        # groups are separated by the frame joint under the number plate.
        half = (
            "       335543143",
            "      4688675465",
            "     5fededd5d55",
            "     eninbcdbdbd",
            "  6fffklnbccacac",
            "5feedeccdbddbdcd",
            "dedddcccccccccrr",
            "cHGgggggggggggHH",
            "bcgHGGGGGGGGGGrr",
            "2baabbabbaabbaab",
            "1233537257257221",
            "2010125035035010",
        )
        for y, row in enumerate(half, 6):
            assert len(row) == 16
            a.line(0, y, (row + row[::-1]).replace(" ", "."))
        a.stamp(0,11, "Y", "L", "d", "b", "2")
        a.stamp(31,12,"r")
        a.stamp(6,4,"  41 ", "245432")
        a.stamp(18,1,"  3563 ", "  4  2", "34    32","  2  3", "   25 ")
        a.stamp(12,5, "  2342")
    else:
        for y, (left, fill, right) in enumerate((
            ("..34","4","43.."), (".456","6","654."), ("3799","9","9973"),
            ("47dH","G","Hd74"), ("3bcb","c","bcb3"), ("3did","d","did3"),
            ("36dd","e","dd63"), ("37H8","9","8H73"), ("3686","6","6863"),
            ("2565","8","5652"), ("12a1","2","1a21"), ("..01","0","10.."),
        ),6):
            a.line(0,y,left+fill*24+right)
        a.stamp(4,6, "324243           342423", " 5655             6556 ")
        a.line(2,8, "7899988999999999999889998887")
        a.line(2,16,"1464632133342211223312364641")
        a.line(1,17,".0210140.0110.00.0110.0410120.")
        # Stainless steel flutes and two-tone glass, with a few lit compartments.
        for x in (1,28):
            a.stamp(x,9, "67", "3n", "4k", "57", "68", "47", "46")
        for x in (4,7,10,13,16,19,22,25):
            a.stamp(x,10,"ni",("yY" if x in (7,22) else "jk"),"de")
        if kind == "dome":
            a.stamp(8,2,"   456666654   ","  89*******98  "," 5jinkinkinkj5 ",
                    "6lkijlijklijkl6","7899*******9987","556666666666655")
            a.line(10,10,"ndbdcndcnbdcnd")
            a.line(10,11,"kdedckdeckedkd")
        elif kind == "lounge":
            a.stamp(11,6, "3454543 ", "4565556 ")
            a.line(12,10,"nniicnnninncnnjicnn.")
            a.line(12,11,"jjkkdjjkyYYdjkllkjj4")
            a.stamp(27,6, "43...", "765..","9875.", "GHdd4", "innnb", "kjkjd",
                    "eedcr","998GR","8765c","65542","4211.", "10...")
    if east:
        a.flip()
    return a


def end_view(kind, south):
    a = Grid(8,28)
    if kind == "motor":
        # A narrow, rounded hood between two inset windshields.
        a.stamp(0,4,
            "  3443  "," 457775 "," 679987 ","34edeed5","3ecsseef","2ckjjkde",
            "3dcffdd5","4e3445df",
            "4d4444ef","3d5654ef","3d4554ef","4e3224df","4e4445df","4ef66ffd",
            "2nifffjn","2jkedefk","bcdfedcc","aGcddcHd","acHbbHcc","2bcHHbc3",
            "1arrrra1","32200223","12013021","01.20.10")
        for y, up in ((8,south), (15,not south)):
            a.stamp(1,y, " 4544 ", "163372", " 3445 ")
            if up:
                a.stamp(0,y-4, " 344554 "," 3 3  3 ","4 4  4 3"," 3  3 3 ","  3432  ")
        if south:
            a.stamp(3,21,"LL", "YH")
        else:
            a.stamp(0,23,"R      R")
    else:
        a.stamp(0,4, " .3443. ",".567776.","56899985")
        for j in range(7,20):
            a.line(0,j, "45788896" if j not in (9,10,15,16) else "45745596")
        a.stamp(0,20, "56899875","4dHGGHd4","3c4004c3","3j4jj4j3",
                "3d4004d3","58433485","45122154","01.00.10")
        if kind == "dome":
            a.stamp(0,6, "  6776  "," 799998 "," 6kjik7 "," 6ljik7 "," 6ljik7 ",
                    " 6ljik7 "," 6ljik7 "," 799998 "," 5kiij5 "," 6lklk6 "," 678986 ")
        if kind == "lounge" and not south:
            a.stamp(0,19, "45788996","56899986","5dHGGHdf","cnniinnc",
                    "djkklkjd","RdcddcdR","579GG975","35744753","01211210")
        elif kind == "lounge":
            a.stamp(0,4, "..3553..",".568886.","56899986")
    return a


def diagonal(kind, right, approaching):
    # Draw a three-quarter view with the near end on the lower right.
    # The receding sprite shows the other end. Opposite grades are relit below.
    a = Grid(22,23)
    if kind == "motor":
        for x in range(16):
            y = 7+x//2
            # Vertical slices run from roof to wheels. The two hoods fall
            # away from the central cab. Metal and paint use separate ramps.
            c = min(x,15-x)
            side = ("...edGHb2", "..fdcGgb3", ".fdccgGb1", "edkccgGa4",
                    "eknccgGa1", "dcbdcgGb4", "dcbdcgGa2","dcbdcHr12")[c]
            a.stamp(x,y,*side)
        # Far bonnet and long roof plane.
        a.stamp(0,5, "   3455", "  4efff4"," 6eeddcc", "4fdddc","dedd")
        for x in range(3,14):
            for dx in range(6):
                a.line(x+dx,7+(x+dx)//2-dx,
                       ("f76544" if x not in (5,8,10,11) else "f64735")[dx])
        a.stamp(3,8,"fnn", " lk","  c")
        a.stamp(11,12,"fin", " lk","  c")
        a.stamp(12,10,
                "     5   ", "   65fe  ", "  7fjnf  ", " 5efikf  ",
                " edefedd ", " dfffffe ", " cdeeeede", " bcdddddd", " cGccccdc",
                " agGcccHc", "  acHGHc2", "  1brrb1 ", "   202   ")
        a.stamp(15,19, "Gc", "bG", "1bc", "120")
        if approaching:
            a.stamp(18,16,"YL", " H")
        else:
            a.stamp(16,18,"r   r")
        # Rear pantograph up. Keep a pixel of sky between the arms.
        a.stamp(4,6, "  33", " 4532")
        a.stamp(11,10,"  34", " 4332")
        if approaching:
            a.stamp(3,2,"  3453", " 4   2", "3     2", " 3   2 ", "  342  ")
        else:
            a.stamp(10,6,"  3453", " 4   2", "3     2", " 3   2 ", "  342  ")
    else:
        for x in range(16):
            y=7+x//2
            glass = "jk" if x%2 else "cd"
            if x in (5,11):
                glass = "wy"
            if kind == "lounge" and x in (8,12,14):
                glass = "ik"
            column = "G"+glass+"e9682"
            if x in (0,15):
                column = "54j56752"
            if x in (2,4,11,13):
                column = column[:-1]+"5"
            a.stamp(x,y,*column)
            if x not in (5,10):
                a.line(x, y+8, "0101201101012010"[x])
        for x in range(16):
            for dx in range(7):
                # Round after combining the axes to avoid pinholes on odd columns.
                y=7+(x+dx)//2-dx
                a.line(x+dx,y, ("G987654" if x not in (3,4,11,12) else "G987444")[dx])
        a.stamp(0,4,"     34","   45"," 56","4","2","3","5","4","5","3","2")
        for u in range(6):
            a.stamp(16+u,14-(u+1)//2,*("Gddc8752","dcdc7651","54003420",
                   "54003420","dcdce651","Gddc7752")[u])
        if kind == "dome":
            a.stamp(4,3,
                "   675", "  79886", " 6l899985", " 5kij999985", " 7kikk899996",
                "  98jijk8kl5", "    7klkijk7", "      98jk7","        87")
        if kind == "lounge" and approaching:
            a.stamp(0,4,"....44","..566",".5789","489","3k","3j","4d")
        if kind == "lounge" and not approaching:
            a.stamp(15,10,
                "  54...", "    64.","   9885", "  8GGe5", " Gdnic4",
                "HdijkdR","ciiljd6","jkldd78","deG9875","R987652","875321.","5201...","1......")
    if not right:
        a.flip()
        # Cool the plane that has turned away from the light.
        shade = dict(zip("fedcG9876","edcbg8765"))
        for y,r in enumerate(a.rows):
            for i in range(7,22):
                if y>=7+(21-i)//2:
                    r[i]=shade.get(r[i],r[i])
    return a


def views(kind):
    return [end_view(kind,False),diagonal(kind,False,False),profile(kind,True),
            diagonal(kind,True,True),end_view(kind,True),diagonal(kind,False,True),
            profile(kind,False),diagonal(kind,True,False)]
