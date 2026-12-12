# UVK10BLE app icon: channel list + location pin (variant 2, "P2_big" is the one used).
# python3 tools/make_icon.py  -> P1_same.png P2_big.png P3_overlap.png v2a_sheet.png in the current folder

from PIL import Image, ImageDraw, ImageFont, ImageFilter
S=4; W=1024*S
TEAL=(90,220,200); WHITE=(255,255,255); LIGHT=(170,205,245); RED=(235,64,64)
def bg(c1=(30,110,200),c2=(10,45,115)):
    im=Image.new("RGB",(W,W)); d=ImageDraw.Draw(im)
    for y in range(W):
        t=y/W; d.line([(0,y),(W,y)],fill=tuple(int(c1[i]*(1-t)+c2[i]*t) for i in range(3)))
    return im
def pin(d,cx,cy,r,col,hole):
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=col)
    d.polygon([(cx-r*0.78,cy+r*0.55),(cx+r*0.78,cy+r*0.55),(cx,cy+r*2.05)],fill=col)
    h=r*0.42; d.ellipse([cx-h,cy-h,cx+h,cy+h],fill=hole)
def shadow(im,cx,cy,r):
    sh=Image.new("L",(W,W),0); sd=ImageDraw.Draw(sh)
    sd.ellipse([cx-r*0.8,cy+r*1.95,cx+r*0.8,cy+r*2.25],fill=90)
    sh=sh.filter(ImageFilter.GaussianBlur(14*S)); im.paste((5,25,70),(0,0),sh)
def rows(d,x0,x1,y0,ws,step=130):
    for i,w in enumerate(ws):
        y=y0+i*step*S; hi=i==0
        d.rounded_rectangle([x0,y,x0+60*S,y+60*S],14*S,fill=TEAL if hi else (120,170,230))
        d.rounded_rectangle([x0+90*S,y+10*S,x0+90*S+(x1-x0-90*S)*w,y+50*S],20*S,fill=WHITE if hi else LIGHT)
def save(im,n): im.resize((1024,1024),Image.LANCZOS).save(n+".png")

# 1: 2a with the signal arcs removed, as it was
im=bg(); d=ImageDraw.Draw(im)
rows(d,150*S,640*S,330*S,(0.62,0.75,0.9,0.6))
pin(d,760*S,280*S,92*S,RED,WHITE)
save(im,"P1_same")

# 2: list centred lower-left, larger pin top-right with a soft shadow
im=bg(); d=ImageDraw.Draw(im)
rows(d,150*S,700*S,380*S,(0.55,0.8,0.95,0.65))
shadow(im,770*S,250*S,120*S); d=ImageDraw.Draw(im)
pin(d,770*S,250*S,120*S,RED,WHITE)
save(im,"P2_big")

# 3: balanced: list over the full width, pin overlapping the first row's end
im=bg(); d=ImageDraw.Draw(im)
rows(d,170*S,850*S,330*S,(0.78,0.85,1.0,0.6))
pin(d,780*S,158*S,100*S,RED,WHITE)       # tip at the end of the first row
save(im,"P3_overlap")

sheet=Image.new("RGB",(3*560+40,620),(245,245,247)); dd=ImageDraw.Draw(sheet)
hf=ImageFont.truetype("/System/Library/Fonts/Hiragino Sans GB.ttc",34)
for i,(n,lab) in enumerate([("P1_same","① 原位置"),("P2_big","② 定位针放大"),("P3_overlap","③ 压在首行上")]):
    ic=Image.open(n+".png").resize((512,512),Image.LANCZOS); m=Image.new("L",(512,512),0); ImageDraw.Draw(m).rounded_rectangle((0,0,511,511),114,fill=255)
    sheet.paste(ic,(40+i*560,30),m); dd.text((40+i*560+170,560),lab,font=hf,fill=(40,40,40))
sheet.save("v2a_sheet.png")
