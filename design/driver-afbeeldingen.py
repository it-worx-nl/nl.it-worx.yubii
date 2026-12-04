import sys
from PIL import Image, ImageDraw, ImageFilter
OUT=sys.argv[1]; N=2000
def canvas(): return Image.new('RGBA',(N,N),(255,255,255,255))
def vgrad(w,h,c1,c2):
    g=Image.new('RGBA',(w,h)); d=ImageDraw.Draw(g)
    for y in range(h):
        t=y/max(1,h-1); d.line([(0,y),(w,y)],fill=tuple(int(c1[i]+(c2[i]-c1[i])*t) for i in range(3))+(255,))
    return g
def hgrad(w,h,c1,c2): return vgrad(h,w,c1,c2).rotate(90,expand=True).transpose(Image.FLIP_TOP_BOTTOM)
def paste_grad(im,box,c1,c2,radius=0,horiz=False):
    x0,y0,x1,y1=[int(v) for v in box]; w,h=x1-x0,y1-y0
    g=(hgrad if horiz else vgrad)(w,h,c1,c2)
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle([0,0,w-1,h-1],radius=radius,fill=255)
    im.paste(g,(x0,y0),m)
def shadow(im,box,radius=40,blur=40,alpha=70,dy=30):
    sh=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(sh)
    x0,y0,x1,y1=box; d.rounded_rectangle([x0,y0+dy,x1,y1+dy],radius=radius,fill=(0,0,0,alpha))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
def floor(im,cx,y,w,alpha=60):
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).ellipse([cx-w/2,y-w*0.06,cx+w/2,y+w*0.06],fill=(0,0,0,alpha))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(35)))
def save(im,name):
    im=im.convert('RGB')
    for n,s in [('xlarge',1000),('large',500),('small',75)]:
        im.resize((s,s),Image.LANCZOS).save(f'{OUT}/{name}_{n}.png')

# 1. rolluik in raam
im=canvas(); d=ImageDraw.Draw(im)
X0,Y0,X1,Y1=430,330,1570,1700
shadow(im,(X0,Y0,X1,Y1),radius=20,blur=50,alpha=60)
paste_grad(im,(X0,Y0,X1,Y1),(250,250,250),(228,228,230),radius=14)          # kozijn
paste_grad(im,(X0+70,Y0+250,X1-70,Y1-70),(150,195,235),(215,235,250))        # glas
d.line([(N/2,Y0+250),(N/2,Y1-70)],fill=(235,235,238),width=26)
paste_grad(im,(X0-30,Y0-40,X1+30,Y0+250),(120,124,130),(84,88,94),radius=16) # kast
d.rectangle([X0-30,Y0+230,X1+30,Y0+250],fill=(70,73,78))
sy0,sy1=Y0+250,Y0+250+700                                                    # lamellen
for y in range(sy0,sy1,46):
    paste_grad(im,(X0+60,y,X1-60,y+44),(170,174,180),(126,130,137))
    d.line([(X0+60,y+44),(X1-60,y+44)],fill=(96,99,105),width=3)
paste_grad(im,(X0+55,sy1,X1-55,sy1+40),(90,93,99),(60,63,68),radius=6)       # eindlat
d.rectangle([X0+55,sy0,X0+75,sy1+40],fill=(110,113,118)); d.rectangle([X1-75,sy0,X1-55,sy1+40],fill=(110,113,118))
paste_grad(im,(X0-40,Y1-20,X1+40,Y1+30),(240,240,242),(205,205,208),radius=10) # vensterbank
save(im,'shutter')

# 2. garagedeur
im=canvas(); d=ImageDraw.Draw(im)
X0,Y0,X1,Y1=280,420,1720,1640
shadow(im,(X0-40,Y0-40,X1+40,Y1),radius=16,blur=50,alpha=55)
paste_grad(im,(X0-40,Y0-40,X1+40,Y1),(242,242,244),(222,222,226),radius=12)
panels=4; ph=(Y1-Y0)/panels
for i in range(panels):
    y=Y0+i*ph
    paste_grad(im,(X0,y,X1,y+ph-8),(86,90,96),(58,61,66))
    for k in range(1,12): d.line([(X0+10,y+k*ph/12),(X1-10,y+k*ph/12)],fill=(72,75,81),width=2)
    d.line([(X0,y+ph-8),(X1,y+ph-8)],fill=(40,42,46),width=8)
paste_grad(im,(N/2-120,Y1-ph/2-18,N/2+120,Y1-ph/2+18),(200,202,206),(150,152,158),radius=18)
floor(im,N/2,Y1+20,1600,50)
save(im,'garagedoor')

# 3. lamp (LED-peer)
im=canvas()
glow=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(glow).ellipse([500,260,1500,1260],fill=(255,214,120,120))
im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(120)))
d=ImageDraw.Draw(im)
bulb=Image.new('L',im.size,0); bd=ImageDraw.Draw(bulb)
bd.ellipse([620,380,1380,1140],fill=255); bd.polygon([(700,980),(1300,980),(1150,1330),(850,1330)],fill=255)
g=vgrad(N,N,(255,250,232),(255,226,160)); im.paste(g,(0,0),bulb)
hl=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(hl).ellipse([720,470,930,700],fill=(255,255,255,170))
im.alpha_composite(hl.filter(ImageFilter.GaussianBlur(40)))
paste_grad(im,(850,1320,1150,1400),(235,235,238),(200,200,205),radius=12)
for i in range(5):
    y=1400+i*52; paste_grad(im,(860,y,1140,y+46),(205,208,212),(150,153,160),radius=20)
d.polygon([(900,1660),(1100,1660),(1040,1740),(960,1740)],fill=(70,70,74))
save(im,'light')

# 4. slimme stekker
im=canvas(); d=ImageDraw.Draw(im)
shadow(im,(620,420,1380,1500),radius=200,blur=60,alpha=70)
paste_grad(im,(620,420,1380,1500),(255,255,255),(226,227,231),radius=200)
d.rounded_rectangle([620,420,1380,1500],radius=200,outline=(210,211,216),width=6)
d.ellipse([730,620,1270,1160],fill=(236,237,240),outline=(205,206,211),width=8)
d.ellipse([845,850,905,910],fill=(55,57,62)); d.ellipse([1095,850,1155,910],fill=(55,57,62))
d.rounded_rectangle([985,640,1015,700],radius=8,fill=(185,186,191)); d.rounded_rectangle([985,1080,1015,1140],radius=8,fill=(185,186,191))
d.ellipse([975,1300,1025,1350],fill=(60,190,110))
floor(im,N/2,1560,700,40)
save(im,'socket')

# 5. bewegingssensor
im=canvas(); d=ImageDraw.Draw(im)
shadow(im,(650,520,1350,1480),radius=160,blur=55,alpha=65)
paste_grad(im,(650,520,1350,1480),(255,255,255),(224,225,229),radius=160)
d.rounded_rectangle([650,520,1350,1480],radius=160,outline=(208,209,214),width=6)
lens=Image.new('L',im.size,0); ImageDraw.Draw(lens).ellipse([780,700,1220,1140],fill=255)
im.paste(vgrad(N,N,(250,250,252),(212,214,220)),(0,0),lens)
for r in range(40,220,36): d.ellipse([1000-r,920-r,1000+r,920+r],outline=(200,202,208),width=4)
hl=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(hl).ellipse([850,760,980,880],fill=(255,255,255,200))
im.alpha_composite(hl.filter(ImageFilter.GaussianBlur(25)))
d.ellipse([985,1300,1015,1330],fill=(90,140,230))
save(im,'sensor')
