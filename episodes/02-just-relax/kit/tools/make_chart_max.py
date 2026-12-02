import os, subprocess, random, math
from PIL import Image, ImageDraw, ImageFont
F='/home/claude/jr/kit/just-relax-handover/tools/fonts/'
def font(n,s): return ImageFont.truetype(F+n,s)
W,H=720,1280
src=Image.open('stills/f4_monitor.jpg').convert('RGB')
CX0,CY0,CX1,CY1=0,10,1438,2566
k=W/(CX1-CX0)
base=src.crop((CX0,CY0,CX1,CY1)).resize((W,H),Image.LANCZOS)
SX0,SY0,SX1,SY1=[round(v) for v in ((85-CX0)*k,(851-CY0)*k,(1363-CX0)*k,(1576-CY0)*k)]
SW,SH=SX1-SX0,SY1-SY0; S=2
random.seed(7)
# price history (open, close) in chart units 0..100, entry at 50
hist=[]; p=38
for i in range(16):
    c=p+random.choice([6,5,4,-3,-2,7,3,-4]); hist.append((p,c)); p=c
# normalise so the last close sits a little above entry (50)
off=56-hist[-1][1]; hist=[(o+off,c+off) for o,c in hist]
ENTRY=50
def y_of(v,lo,hi): return (1-(v-lo)/(hi-lo))*(SH*S-150)+70
def screen(extra, lo=20, hi=80, flood=0.0, pnl="+$42.10", pnl_col=(60,220,110)):
    bg=(int(14+150*flood),int(16-6*flood),int(22-10*flood))
    im=Image.new('RGB',(SW*S,SH*S),bg); d=ImageDraw.Draw(im); w=SW*S
    for gy in range(5):
        yy=70+gy*(SH*S-150)/4; d.line((20,yy,w-20,yy),fill=(bg[0]+22,bg[1]+22,bg[2]+26),width=2)
    cs=hist+extra; n=22; cw=w/(n+1)
    for i,(o,c) in enumerate(cs):
        x=cw*(i+0.9); up=c>=o; col=(52,199,89) if up else (255,59,48)
        y0,y1=y_of(max(o,c),lo,hi),y_of(min(o,c),lo,hi)
        d.line((x,y0-14,x,y1+14),fill=col,width=5)
        d.rectangle((x-cw*0.32,y0,x+cw*0.32,max(y1,y0+4)),fill=col)
    ye=y_of(ENTRY,lo,hi)
    for xx in range(20,w-20,36): d.line((xx,ye,xx+20,ye),fill=(255,214,10),width=4)
    d.rectangle((w-250,ye-52,w-20,ye-6),fill=(255,214,10)); d.text((w-240,ye-52),"BUY 0.56",font=font('Nunito-Black.ttf',40),fill=(20,20,20))
    d.text((24,10),"NQ  1m",font=font('Nunito-Black.ttf',40),fill=(200,200,210))
    tw=d.textlength(pnl,font=font('Nunito-Black.ttf',64)); d.text((w-tw-24,SH*S-84),pnl,font=font('Nunito-Black.ttf',64),fill=pnl_col)
    return im.resize((SW,SH),Image.LANCZOS)
def mask():
    m=Image.new('L',(SW,SH),0); ImageDraw.Draw(m).rounded_rectangle((0,0,SW-1,SH-1),16,fill=255); return m
M=mask()
def frame(scr,shake=(0,0),tint=0.0):
    im=base.copy(); im.paste(scr,(SX0,SY0),M)
    if tint>0:
        r=Image.new('RGB',(W,H),(255,30,20)); im=Image.blend(im,r,tint*0.35)
    if shake!=(0,0):
        o=Image.new('RGB',(W,H),(0,0,0)); o.paste(im.resize((W+40,H+70)),(-20+shake[0],-35+shake[1])); im=o
    return im
def render(name,frames):
    d=f'build/{name}_frames'; os.makedirs(d,exist_ok=True)
    for i,im in enumerate(frames): im.save(f'{d}/{i:04d}.png')
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-i',f'{d}/%04d.png','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-shortest','-c:v','libx264','-crf','14','-pix_fmt','yuv420p','-c:a','aac',f'source-clips/{name}.mp4'],check=True)
# A: hovering just above entry, last candle wobbling (2.8s)
fa=[]
for i in range(68):
    t=i/24; c=56+2.2*math.sin(t*5.1)+1.2*math.sin(t*11.3); o=56
    pv=(c-ENTRY)*7; fa.append(frame(screen([(o,c)],pnl=f"+${pv:,.2f}")))
render('chart_a',fa)
# B: red candles pressing down onto the entry line (2.0s)
fb=[]; steps=[(56,54),(54,52.4),(52.4,51)]
for i in range(48):
    t=i/24; ex=[]
    for j,(o,c) in enumerate(steps):
        a=min(1,max(0,(t-0.15-j*0.55)/0.35))
        if a>0: ex.append((o,o+(c-o)*a))
    cur=ex[-1][1] if ex else 56
    cur+=0.25*math.sin(t*14); 
    pv=(cur-ENTRY)*7; fb.append(frame(screen(ex,pnl=f"+${pv:,.2f}" if pv>=0 else f"-${-pv:,.2f}",pnl_col=(60,220,110) if pv>10 else (255,214,10))))
render('chart_b',fb)
# C: the giant red candle (1.3s): starts at 0.2s, falls in 0.22s, flood + shake
fc=[]
for i in range(31):
    t=i/24; ex=list(steps)
    a=min(1,max(0,(t-0.2)/0.22)); bottom=51-(51-(-40))*a
    if a>0: ex.append((51,bottom))
    flood=min(1,max(0,(t-0.36)/0.25))
    pv=(max(bottom,-40)-ENTRY)*53
    pnl="+$7.00" if a==0 else f"-${-pv:,.0f}"
    sh=(0,0)
    if 0.36<=t<0.8: amp=int(16*(1-(t-0.36)/0.44)); sh=(random.randint(-amp,amp),random.randint(-amp,amp))
    fc.append(frame(screen(ex,lo=20,hi=80,flood=flood*0.85,pnl=pnl,pnl_col=(255,255,255) if flood>0.3 else (255,59,48)),shake=sh,tint=flood))
render('chart_c',fc)
fa[10].save('build/chart_a.png'); fb[-1].save('build/chart_b.png'); fc[-1].save('build/chart_c.png'); fc[12].save('build/chart_c_mid.png'); print(SX0,SY0,SX1,SY1)
