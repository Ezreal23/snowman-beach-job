#!/usr/bin/env python3
"""Snowman on His First Beach Job: The Melting Ice Cream Seller.

Original family-friendly picture, drawn entirely with Python stdlib.
1024x1024 PNG, 2x supersampling, deterministic.
"""
import os, zlib, struct, math

W = H = 1024
SS = 2
IW, IH = W * SS, H * SS
buf = bytearray(IW * IH * 3)

def C(hexs):
    return (int(hexs[1:3],16), int(hexs[3:5],16), int(hexs[5:7],16))

def put(x, y, col):
    if 0 <= x < IW and 0 <= y < IH:
        i = (y * IW + x) * 3
        buf[i:i+3] = bytes(col)

def span(y, x0, x1, col):
    if y < 0 or y >= IH: return
    x0 = max(0, int(x0)); x1 = min(IW-1, int(x1))
    if x1 < x0: return
    i = (y * IW + x0) * 3
    buf[i:i+(x1-x0+1)*3] = bytes(col) * (x1-x0+1)

def rect(x, y, w, h, col):
    for yy in range(int(y*SS), int((y+h)*SS)):
        span(yy, x*SS, (x+w)*SS-1, col)

def ellipse(cx, cy, rx, ry, col):
    cx, cy, rx, ry = cx*SS, cy*SS, rx*SS, ry*SS
    for yy in range(int(cy-ry), int(cy+ry)+1):
        t = (yy-cy)/ry if ry else 0
        if abs(t) > 1: continue
        dx = rx * math.sqrt(max(0.0, 1-t*t))
        span(yy, cx-dx, cx+dx, col)

def circle(cx, cy, r, col): ellipse(cx, cy, r, r, col)

def polygon(pts, col):
    p = [(x*SS, y*SS) for x, y in pts]
    ys = [q[1] for q in p]
    for yy in range(int(min(ys)), int(max(ys))+1):
        nodes = []
        n = len(p)
        for i in range(n):
            x1,y1 = p[i]; x2,y2 = p[(i+1)%n]
            if (y1 <= yy < y2) or (y2 <= yy < y1):
                nodes.append(x1 + (yy-y1)*(x2-x1)/(y2-y1))
        nodes.sort()
        for i in range(0, len(nodes)-1, 2):
            span(yy, nodes[i], nodes[i+1], col)

def line(x1,y1,x2,y2,w,col):
    steps = max(2, int(math.hypot(x2-x1, y2-y1)*SS))
    for i in range(steps+1):
        t = i/steps
        circle(x1+(x2-x1)*t, y1+(y2-y1)*t, w/2, col)

def polyline(pts, w, col):
    for a,b in zip(pts, pts[1:]): line(a[0],a[1],b[0],b[1],w,col)

def arc(cx,cy,rx,ry,a0,a1,w,col):
    steps = 90
    prev = None
    for i in range(steps+1):
        a = math.radians(a0+(a1-a0)*i/steps)
        pt = (cx+rx*math.cos(a), cy+ry*math.sin(a))
        if prev: line(prev[0],prev[1],pt[0],pt[1],w,col)
        prev = pt

def rrect(x,y,w,h,r,col):
    rect(x+r,y,w-2*r,h,col); rect(x,y+r,w,h-2*r,col)
    for cx,cy in [(x+r,y+r),(x+w-r,y+r),(x+r,y+h-r),(x+w-r,y+h-r)]:
        circle(cx,cy,r,col)

def drop(cx,cy,s,col):
    polygon([(cx,cy-s),(cx-s*0.62,cy+s*0.25),(cx+s*0.62,cy+s*0.25)],col)
    ellipse(cx,cy+s*0.28,s*0.62,s*0.55,col)

# palette
SKY1,SKY2 = C("#4FC3F7"), C("#CDEFFD")
SEA,SEA2 = C("#1499C9"), C("#35C4DC")
SAND,SAND2 = C("#F7DC9A"), C("#EDC978")
WHITE,CREAM = C("#FFFFFF"), C("#FFF8EA")
SHADE = C("#DCEEF7")
INK = C("#263238")
RED,RED2 = C("#E8453C"), C("#C62828")
TEAL = C("#0E9594")
ORANGE = C("#F57C00")
BROWN = C("#6D4C2F")
PINK = C("#F78FB3")
MINT = C("#7ED6A5")
CHOC = C("#7B4B2A")
YELLOW = C("#FFD93B")
BLUE = C("#4FC3F7")
GREEN = C("#2E9E5B")

def draw():
    # sky gradient
    for y in range(0, 470):
        t = y/470
        col = tuple(int(SKY1[i]+(SKY2[i]-SKY1[i])*t) for i in range(3))
        rect(0,y,W,1,col)
    # sun + rays top-right
    for k in range(12):
        a = math.radians(k*30+8)
        x1,y1 = 880+78*math.cos(a), 118+78*math.sin(a)
        x2,y2 = 880+128*math.cos(a), 118+128*math.sin(a)
        line(x1,y1,x2,y2,13,YELLOW)
    circle(880,118,72,YELLOW); circle(880,118,60,C("#FFE873"))
    # clouds
    for cx,cy,s in [(190,105,1.0),(480,72,0.75),(665,150,0.6)]:
        for dx,dy,r in [(-55,8,34),(0,-12,46),(58,8,36),(0,14,42)]:
            ellipse(cx+dx*s,cy+dy*s,r*s,r*0.62*s,WHITE)
    # seagulls
    for cx,cy,s in [(350,165,1),(430,205,0.7),(610,95,0.8)]:
        arc(cx-22*s,cy,24*s,13*s,200,345,5,INK)
        arc(cx+22*s,cy,24*s,13*s,195,340,5,INK)
    # sea
    rect(0,430,W,150,SEA)
    for y in range(430,580):
        t=(y-430)/150
        col=tuple(int(SEA[i]+(SEA2[i]-SEA[i])*t) for i in range(3))
        rect(0,y,W,1,col)
    for i,(x,y,w) in enumerate([(60,470,90),(300,500,120),(620,465,100),(820,520,130),(150,545,140),(520,550,110)]):
        arc(x,y,w/2,10,180,360,5,WHITE)
    # sailboat (in the open sea gap between cart and snowman)
    polygon([(472,455),(472,388),(516,455)],WHITE)
    polygon([(465,455),(465,405),(438,455)],C("#FFECB3"))
    line(469,384,469,458,6,BROWN)
    polygon([(428,458),(526,458),(504,482),(448,482)],RED2)
    # sand
    rect(0,565,W,H-565,SAND)
    ellipse(512,565,720,42,SAND)
    for x,y in [(90,640),(950,650),(420,960),(880,950),(70,940),(720,610)]:
        ellipse(x,y,55,10,SAND2)
    # palm top-left
    polyline([(38,560),(55,430),(88,300),(128,205)],26,BROWN)
    for ang in [195,225,255,285,320,350]:
        a=math.radians(ang)
        pts=[(128,205)]
        for t in [0.33,0.66,1.0]:
            pts.append((128+190*t*math.cos(a), 205+150*t*math.sin(a)+95*t*t))
        polyline(pts,15,GREEN)
    for dx,dy in [(-16,16),(14,20),(0,34)]:
        circle(128+dx,205+dy,17,C("#8D6E63"))
    # beach umbrella cropped at far right edge, clear of the hero cone
    line(1005,745,985,505,9,BROWN)
    for i in range(6):
        col = TEAL if i%2==0 else WHITE
        a0=math.radians(180+i*30); a1=math.radians(180+(i+1)*30)
        polygon([(985,505),(985+140*math.cos(a0),505+88*math.sin(a0)),
                 (985+140*math.cos(a1),505+88*math.sin(a1))],col)
    # beach ball, bottom right background
    circle(952,800,36,RED)
    ellipse(952,800,23,36,WHITE)
    ellipse(952,800,11,36,TEAL)
    circle(952,800,8,YELLOW)

    # ---------- ice-cream cart (left) ----------
    # shadow
    ellipse(265,902,215,30,C("#E3BE72"))
    # poles + awning
    line(105,640,105,455,10,BROWN); line(425,640,425,455,10,BROWN)
    # contiguous sloped striped awning (one roof, not separate bells)
    for i in range(7):
        col = RED if i%2==0 else CREAM
        tx0, tx1 = 92+i*50, 92+(i+1)*50
        bx0, bx1 = 64+i*57, 64+(i+1)*57
        polygon([(tx0,402),(tx1,402),(bx1,478),(bx0,478)],col)
        ellipse((bx0+bx1)/2,480,28,14,col)
    rect(84,394,364,14,BROWN)
    # thermometer gag on right pole (no text), big and readable
    rrect(436,492,30,128,15,WHITE)
    rrect(440,496,22,120,11,C("#E3F2FD"))
    rect(447,528,8,74,RED); circle(451,604,15,RED); circle(446,599,5,C("#FF8A80"))
    for yy in [512,534,556,578]: line(436,yy,447,yy,3,INK)
    # cart body
    rrect(88,640,356,205,22,CREAM)
    rrect(88,640,356,58,22,TEAL)
    rect(88,678,356,20,TEAL)
    for i,col in enumerate([PINK,MINT,CHOC,YELLOW]):
        cx=145+i*82
        ellipse(cx,668,34,22,col); circle(cx-12,655,13,col); circle(cx+13,653,11,col)
    # cone picture on cart front
    polygon([(238,812),(294,812),(266,872)],C("#E0A458"))
    for yy in [826,842,856]: line(266-(872-yy)*0.42,yy,266+(872-yy)*0.42,yy,3,C("#B97A35"))
    circle(266,792,34,PINK); circle(243,806,22,PINK); circle(290,806,22,PINK)
    circle(266,758,9,RED)
    # stripes low
    for i in range(6):
        if i%2==0: rect(105+i*56,812,28,26,RED)
    # scoops sitting in the tubs (one clear row, no double cones)
    for i,col in enumerate([PINK,MINT,CHOC,YELLOW]):
        cx=145+i*82
        circle(cx,632,27,col); circle(cx-9,618,8,WHITE)
    # stack of spare cones in a holder at the counter's left end
    polygon([(96,612),(128,612),(112,662)],C("#E0A458"))
    polygon([(96,596),(128,596),(112,640)],C("#EDB96E"))
    line(100,606,124,606,4,C("#B97A35"))
    # (emergency ice cubes live in his apron pocket instead)
    # wheels
    for cx in [150,382]:
        circle(cx,868,42,INK); circle(cx,868,26,C("#ECEFF1")); circle(cx,868,9,RED)
        for ang in [0,60,120]:
            a=math.radians(ang)
            line(cx-22*math.cos(a),868-22*math.sin(a),cx+22*math.cos(a),868+22*math.sin(a),5,C("#90A4AE"))
    line(444,790,505,835,11,BROWN)  # handle

    # ---------- snowman (center-right, hero) ----------
    ellipse(655,922,240,34,C("#E3BE72"))          # ground shadow
    ellipse(655,908,232,44,C("#A5E3FA"))          # melt puddle, spreading
    ellipse(500,918,70,18,C("#A5E3FA"))
    ellipse(815,912,62,16,C("#A5E3FA"))
    ellipse(590,898,85,16,C("#E1F5FE"))
    ellipse(735,920,65,12,C("#E1F5FE"))
    # heat shimmer waves rising off him (smooth sine, not lightning)
    for hx in [530,770]:
        pts=[(hx+11*math.sin(t*9.0), 334-t*92) for t in [i/24 for i in range(25)]]
        polyline(pts,7,C("#FB8C00"))
    # waving stick arm (left, up) behind body
    polyline([(560,640),(505,552),(478,458)],13,BROWN)
    polyline([(478,458),(450,420)],8,BROWN)
    polyline([(478,458),(486,410)],8,BROWN)
    polyline([(478,458),(514,430)],8,BROWN)
    # base: slumping and sagging to one side, melting into the puddle
    ellipse(652,845,176,88,C("#C7E6F5"))          # pale outline vs sand
    ellipse(655,838,168,86,WHITE)
    ellipse(560,872,72,38,WHITE)                  # sagging melt lobes
    ellipse(752,868,66,36,WHITE)
    ellipse(655,878,140,42,SHADE)
    ellipse(640,822,150,74,WHITE)
    # torso with pale outline so white reads against sky/sand
    ellipse(655,672,133,137,C("#C7E6F5"))
    ellipse(655,672,128,132,WHITE)
    ellipse(702,702,84,104,SHADE)
    ellipse(640,665,112,122,WHITE)
    # apron: smaller, with straps and white trim, belly still visible
    line(600,612,622,566,13,TEAL); line(710,612,688,566,13,TEAL)
    polygon([(592,618),(718,618),(736,788),(574,788)],TEAL)
    polygon([(592,618),(718,618),(723,662),(587,662)],C("#12B5B3"))
    polyline([(574,788),(736,788)],7,CREAM)
    rrect(618,712,74,54,10,C("#0B7C7B"))
    polyline([(618,726),(692,726)],5,C("#12B5B3"))
    # two distinct ice cubes peeking from apron pocket
    for dx in [-20,14]:
        rrect(643+dx,694,26,26,5,C("#9ADCF7"))
        rrect(643+dx,694,26,12,5,C("#E1F5FE"))
    # buttons above apron
    circle(655,600,10,INK)
    # scarf
    ellipse(655,548,92,30,RED)
    polygon([(714,552),(750,558),(740,642),(706,630)],RED2)
    for i in range(4): line(710+i*9,632,707+i*9,650,5,RED2)
    for i in range(5): ellipse(590+i*33,548,15,27,RED2 if i%2 else RED)
    # head, tilted feel: offset + droopy side
    circle(648,448,104,WHITE)
    ellipse(700,485,62,58,SHADE)
    ellipse(640,440,92,94,WHITE)
    ellipse(575,505,34,42,WHITE)   # melting cheek sag
    # classic ice-cream seller cap: white crown, red band and brim
    ellipse(648,370,98,54,C("#C7E6F5"))
    ellipse(648,368,94,52,WHITE)
    polygon([(556,384),(740,384),(726,352),(570,352)],RED)
    ellipse(648,390,120,23,RED2)    # brim
    ellipse(648,384,120,19,RED)
    circle(648,322,15,RED)
    # face: brave strained smile
    # raised worried brows
    polyline([(568,420),(600,406),(628,414)],8,INK)
    polyline([(672,410),(700,400),(726,412)],8,INK)
    circle(600,442,11,INK); circle(696,438,11,INK)
    circle(604,438,4,WHITE); circle(700,434,4,WHITE)
    # drooping carrot nose: short, thick, wilting in the heat
    polygon([(638,448),(640,488),(738,522)],ORANGE)
    polygon([(638,448),(738,522),(652,494)],C("#FB8C00"))
    line(676,478,682,500,5,C("#E65100")); line(702,494,706,510,5,C("#E65100"))
    # brave grin: open smile with clenched teeth, one corner trembling up
    polygon([(600,498),(694,493),(684,528),(614,532)],C("#7B2D26"))
    polygon([(604,499),(690,494),(687,509),(609,513)],WHITE)
    for tx in [626,646,666]:
        line(tx,497,tx-2,510,4,C("#B0BEC5"))
    arc(648,494,56,38,10,170,8,INK)
    # rosy overheated cheeks
    ellipse(566,492,24,15,PINK); ellipse(724,486,22,14,PINK)
    # sweat + melt drips
    for cx,cy,s in [(528,405,20),(540,478,16),(762,420,18),(748,500,14),(648,565,15)]:
        drop(cx,cy,s,BLUE)
    # chin drip stretching down
    polygon([(636,528),(656,528),(650,592),(642,592)],C("#D6F0FC"))
    drop(646,600,15,C("#AEE6FA"))
    # melt streaks on torso side
    for x,y,l in [(545,640,80),(762,630,95),(575,760,60)]:
        polyline([(x,y),(x-6,y+l*0.5),(x,y+l)],13,C("#D6F0FC"))
        drop(x,y+l+12,13,C("#AEE6FA"))
    # bowtie
    polygon([(655,578),(612,558),(612,598)],YELLOW)
    polygon([(655,578),(698,558),(698,598)],YELLOW)
    circle(655,578,11,ORANGE)
    # right arm proudly holding cone out toward viewer/right
    polyline([(755,655),(832,618),(884,566)],13,BROWN)
    # the hero cone
    polygon([(862,520),(938,520),(900,632)],C("#E0A458"))
    for yy in [548,574,598]:
        wdt=(632-yy)*0.34
        line(900-wdt,yy,900+wdt,yy,4,C("#B97A35"))
    line(878,532,916,592,4,C("#B97A35")); line(922,532,884,592,4,C("#B97A35"))
    circle(900,492,52,PINK); circle(862,514,32,PINK); circle(938,514,32,PINK)
    circle(882,462,16,C("#FFC2D6"))
    circle(900,440,13,RED); polyline([(900,434),(912,416)],5,GREEN)
    drop(858,545,13,PINK)  # melting scoop drip
    # stick fingers gripping the cone
    polyline([(884,566),(874,542)],8,BROWN)
    polyline([(884,566),(910,552)],8,BROWN)

    # crab customer bottom-right, coin raised
    ellipse(905,948,58,36,RED)
    circle(882,928,13,WHITE); circle(928,928,13,WHITE)
    circle(882,928,6,INK); circle(928,928,6,INK)
    arc(905,942,20,12,20,160,5,INK)
    # round claws with a notch; left claw holds up a coin to pay
    circle(832,920,31,RED); polygon([(834,918),(814,896),(842,894)],SAND)
    circle(978,920,31,RED); polygon([(976,918),(996,896),(968,894)],SAND)
    circle(820,878,18,YELLOW); circle(820,878,12,C("#FFE873"))
    circle(820,878,5,ORANGE)
    for dx in [-42,-18,18,42]:
        polyline([(905+dx,972),(905+dx*1.5,992)],9,RED2)
    # shells / starfish on sand
    for cx,cy in [(120,955),(500,965)]:
        for k in range(5):
            a=math.radians(-90+k*72)
            line(cx,cy,cx+26*math.cos(a),cy+26*math.sin(a),13,ORANGE)
        circle(cx,cy,11,C("#FFB74D"))
    ellipse(330,945,30,18,PINK); arc(330,945,22,13,180,360,4,RED2)

def downscale():
    out = bytearray(W*H*3)
    for y in range(H):
        for x in range(W):
            i00=((2*y)*IW+2*x)*3; i01=i00+3; i10=i00+IW*3; i11=i10+3
            o=(y*W+x)*3
            for ch in range(3):
                out[o+ch]=(buf[i00+ch]+buf[i01+ch]+buf[i10+ch]+buf[i11+ch]+2)//4
    return bytes(out)

def write_png(path, raw):
    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag+data) & 0xffffffff)
    scan = b"".join(b"\x00"+raw[y*W*3:(y+1)*W*3] for y in range(H))
    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(scan, 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f: f.write(png)

def main():
    draw()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(outdir, exist_ok=True)
    write_png(os.path.join(outdir, "entry.png"), downscale())

if __name__ == "__main__":
    main()
