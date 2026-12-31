"""An original, silent 30 fps type and motion test. Run from the project root on Debian with fonts-open-sans and fonts-urw-base35."""
import math as m, sys, subprocess
import numpy as np
from PIL import Image as I, ImageDraw as D, ImageFont as F, ImageFilter as B
from functools import lru_cache

W,H=1080,1920
gold='#e8c384'
white='#fbf6e9'
ink='#0b2a26'
pi=m.pi
def ease(x): return 1-(1-min(1,max(x,0)))**3
def mix(a,b,x): return tuple(round(i+(j-i)*x) for i,j in zip(a,b))
def vec(x,y,r,theta): return (x+r*m.sin(theta),y-r*m.cos(theta))
def circ(x,y,r):return (x-r,y-r,x+r,y+r)
@lru_cache(None)
def font(s,z):
    return F.truetype({'sem':'/usr/share/fonts/truetype/open-sans/OpenSans-Semibold.ttf','reg':'/usr/share/fonts/truetype/open-sans/OpenSans-Regular.ttf','rom':'/usr/share/fonts/opentype/urw-base35/P052-Roman.otf','it':'/usr/share/fonts/opentype/urw-base35/P052-Italic.otf'}[s],z)
def track(draw,x,y,t,s,k,c,face='sem'):
    f=font(face,s)
    xx=x-(f.getlength(t)+k*(len(t)-1))/2
    for l in t:
        draw.text((xx,y),l,c,f,anchor='ls')
        xx+=f.getlength(l)+k

def field(w,h,light):
    y,x=np.ogrid[:h,:w]
    rng=np.random.default_rng(41)
    r=((x-w*.32)**2+(y-h*.3)**2)**.5/w
    v=np.exp(-1.95*r*r)+.09*np.cos(x/520.+y/460.)
    col=(np.array([233,224,204])+v[:,:,None]*[19,20,24]) if light else np.array([3,12,13])+v[:,:,None]*[7,27,23]
    col+=rng.normal(0,1.25,(h,w,1))
    return I.fromarray(col.clip(0,255).astype('uint8'))
dark=field(W,H,False)
paper=field(W,H,True)
# The engraving and reflected light stay fixed to the dial.
R=1300
N=R*2
def dial():
    dst=np.zeros((N,N,4),np.uint8)
    rng=np.random.default_rng(14)
    for a in range(0,N,100):
        y,x=np.ogrid[a:a+100,:N]
        y=y-R
        x=x-R
        r=np.hypot(x,y)/R
        t=np.arctan2(y,x)
        noise=rng.normal(0,1.8,r.shape)
        glow=.36+.27*np.cos(t*2+1.1)+.14*np.sin(7*t-r)+.16*np.cos(t*4)
        rays=(np.cos(t*1455)+np.sin(t*2853)+np.sin(t*2236))*1.5
        q=glow*(1.22-.58*r)+.22*(1-r)
        c=np.array([6,22,25])+q[:,:,None]*[14,65,55]+(noise+rays)[:,:,None]
        metal=.53+.21*np.cos(2*t+.82)+.18*np.sin(5*t-.93)+.14*np.cos(11*t)+.1*np.sin(17*t)
        def band(start,end,val):
            hit=(r>=start)&(r<end)
            amt=np.clip((metal+val)[hit],0,1)
            c[hit]=[55,34,14]+amt[:,None]*[203,193,163]+noise[hit][:,None]*1.9
        c[(r>.795)&(r<.909)]*=.58
        for lo,hi,v in [(.793,.795,0),(.89,.892,-.1),(.904,.911,.05),(.911,.926,-.25),(.926,.932,.28),(.932,.956,-.03),(.956,.958,.33),(.958,.963,-.43),(.963,.993,-.05+.19*np.sin(360*t)),(.993,.999,-.3)]:
            band(lo,hi,v)
        dst[a:a+100,:,:3]=c.clip(0,255).astype('uint8')
        dst[a:a+100,:,3]=(r<.999)*255
    b=I.fromarray(dst)
    d=D.Draw(b)
    for n in range(300):
        t=n*2*pi/300
        d.line([vec(R,R,R*(.815 if n%5==0 else .856),t),vec(R,R,R*.881,t)],gold if n%5==0 else '#b4b393',width=5 if n%5==0 else 2)
    for n in range(12):
        t=n*pi/6
        d.text(vec(R,R,.675*R,t),str(n or 12),white,font('rom',158),anchor='mm')
        d.text(vec(R,R,.755*R,t),str(n*5 or 60).zfill(2),gold,font('sem',32),anchor='mm')
        d.polygon([vec(R,R,R*q,t+e) for q,e in [(.813,0),(.885,-.013),(.885,.013)]],fill='#ffdc91')
    track(d,R,R*.66,'MERIDIAN',60,14,white,'rom')
    track(d,R,R*.713,'AUTOMATIC',28,8,gold)
    track(d,R,R*1.38,'28 800',43,12,white,'rom')
    track(d,R,R*1.428,'BEATS PER HOUR',23,5,gold)
    return b
face=dial()
# Shading at the bottom of the macro shot leaves a clear caption area.
shade=I.new('RGBA',(W,H),(3,12,13))
shade.putalpha(I.fromarray(np.tile((np.clip((np.arange(H)-850)/425,0,1)**1.55*255).astype('uint8')[:,None],(1,W))))
def watch(im,x,y,r,t):
    x,y,r=round(x),round(y),round(r)
    clip=(max(0,x-r),max(0,y-r),min(W,x+r),min(H,y+r))
    dst=face.transform((clip[2]-clip[0],clip[3]-clip[1]), I.Transform.AFFINE,(R/r,0,(clip[0]-x+r)*R/r,0,R/r,(clip[1]-y+r)*R/r),I.Resampling.BICUBIC)
    im.paste(dst,clip[:2],dst)
    d=D.Draw(im)
    def blade(th,L,width):
        def pos(q,z):return (x+r*(m.sin(th)*q+m.cos(th)*z),y+r*(-m.cos(th)*q+m.sin(th)*z))
        outline=[pos(-.08,0),pos(.18,-width),pos(L,0),pos(.18,width)]
        d.polygon([(X+6,Y+9) for X,Y in outline],'#091610')
        d.polygon(outline,'#a3753b')
        d.polygon(outline[:3],'#ffeab8')
        d.line((pos(.12,0),pos(L*.83,0)),ink, max(2,int(r*width*.55)))
    blade((10+15/60+(4.5+t)/3600)*pi/6,.585,.042)
    blade((15+(4.5+t)/60)*pi/30,.818,.031)
    th=(4.5+m.floor(t*8)/8)*pi/30
    for delta,color in [(r*.009,'#001811'),(0,'#ffd188')]:
        q=lambda z:vec(x+delta,y+delta,r*z,th)
        d.line([q(-.232),q(.878)],color,max(3,round(r*.006)))
        d.ellipse(circ(*q(-.21),r*.031),outline=color,width=max(3,int(r*.007)))
    for frac,c in [(.047,'#78532d'),(.04,'#ffdfa2'),(.025,'#152726'),(.012,'#eeca83')]:d.ellipse(circ(x,y,r*frac),c)
def header(im,light):
    d=D.Draw(im)
    c=ink if light else gold
    track(d,540,206,'MECHANICAL TIME',25,9,c)
    d.line((430,247,650,247),c,2)
def caption(im,words,f,light):
    # Reserve the complete line box before any word appears.
    ww=[font(s,z).getlength(w) for w,s,z,c,k in words]
    x=(W-sum(ww)-20*(len(ww)-1))/2-15
    for j,(w,s,z,c,k) in enumerate(words):
        e=ease((f-k)/7)
        if e>0:
            msk=I.new('L',(W,215))
            D.Draw(msk).text((x,133+24*(1-e)),w,round(255*e),font(s,z),anchor='ls')
            im.paste(c,(0,1275,W,1490),msk)
        x+=ww[j]+20
def steps(im,f):
    d=D.Draw(im)
    x,y=540,787
    n=min(8,1+int(max(0,f-9)*8/30))
    for i in range(120):
        a=i*pi/60
        d.line([vec(x,y,350 if i%15==0 else 371,a),vec(x,y,390,a)],ink if i%15==0 else '#b6ae98',6 if i%15==0 else 2)
    d.ellipse(circ(x,y,320),outline='#c7bda6',width=2)
    for i in range(8):
        a=i*pi/4
        c='#96602b' if i<n else '#b7b29f'
        d.ellipse(circ(*vec(x,y,320,a),12 if i<n else 6),c)
        if i==n-1:d.ellipse(circ(*vec(x,y,320,a),24),outline=c,width=2)
    d.arc(circ(x,y,321),-90,-90+45*(n-1),fill='#96602b',width=4)
    d.text((x,866),str(n),ink,font('rom',318),anchor='ms')
    track(d,x,957,'STEPS  /  SEC',25,6,'#6e502f')
def make(i):
    if i<84:
        im=dark.copy()
        watch(im,round(415-i*.9),1078+i*.45,1100+i*.70,i/30)
        im.paste(shade,(0,0),shade)
        caption(im,[('One','sem',92,white,3),('second.','it',119,gold,10)],i,False)
    elif i<168:
        f=i-84
        im=paper.copy()
        header(im,True)
        steps(im,f)
        caption(im,[('Eight','sem',86,ink,0),('tiny','it',112,'#86521e',6),('steps.','sem',86,ink,10)],f,True)
    else:
        f=i-168
        im=dark.copy()
        header(im,False)
        rad=443+29*(1-ease(f/100))
        watch(im,540,770,rad,i/30)
        caption(im,[('A','sem',78,white,2),('smoother','it',104,gold,6),('sweep.','sem',78,white,12)],f,False)
    return im
if __name__=='__main__':
    if 'test' in sys.argv:
        panel=I.new('RGB',(1350,800))
        for j,i in enumerate([55,133,224]):
            panel.paste(make(i).resize((450,800),I.Resampling.LANCZOS),(450*j,0))
        panel.save('proof.png')
    else:
        p=subprocess.Popen(['ffmpeg','-v','error','-n','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-an','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','16','-movflags','+faststart','Type-and-motion-study.mp4'],stdin=subprocess.PIPE)
        for i in range(270):
            p.stdin.write(make(i).tobytes())
        p.stdin.close()
        assert p.wait()==0
