from pathlib import Path
import subprocess, numpy as np
p=subprocess.Popen(['ffmpeg','-loglevel','error','-i','in.mp4','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
def hx(x):return '#%02X%02X%02X'%tuple(np.array(x).astype(int))
fp=open('stats','w')
def log(n,*args):print(n,*args,file=fp,flush=True)
def box(n,key,m,ox,oy):
 y,x=np.where(m)
 if len(x)>25:log(n,key,x.min()+ox,y.min()+oy,x.max()+ox,y.max()+oy,len(x))
for n in range(1866):
 im=np.frombuffer(p.stdout.read(1920*1080*3),np.uint8).reshape(1920,1080,3)
 if n%15==0 or n in [35,46,48,77,84,103,119,128,138,141,167,190,214,234,279,294,324,366,410,497,534,559,591,618,641,657,663,710,731,778,816,843,858,889,897,917,962,985,1002,1055,1098,1129,1169,1198,1219,1240,1258,1296,1309,1379,1427,1487,1527,1559,1631,1689,1732,1745,1752,1768,1799,1843,1859,1862,1865]:
  log(n,'surface',*[hx(np.median(im[y:y+35,x:x+35],axis=(0,1))) for x,y in [(18,45),(865,1760),(55,885),(528,885)]])
 if n in [38,75,137,285,365,495,555,657,780,960,1002,1169,1198,1380,1485,1560,1635,1845]:
  m=im[285:640,40:-40]
  u,c=np.unique(m.reshape(-1,3),axis=0,return_counts=True)
  log(n,'colours',*[hx(x) for x in u[c.argsort()[-12:][::-1]]])
 if n<47 or n>=1863:
  b=[(155,600,403,740),(430,600,925,740),(250,770,450,975),(486,770,856,975),(183,990,907,1165)]
  log(n,'hook',*[int(np.percentile(im[y:k,x:j,0],95)) for x,y,j,k in b])
  if n in [0,40]:
   for i,(x,y,j,k) in enumerate(b):
    m=im[y:k,x:j,0]>68
    box(n,'hook'+str(i),m,x,y)
   m=im[410:540,:,0]>180
   box(n,'pill',m,0,410)
  box(n,'eyes',im[1240:1580,:,0]>122,0,1240)
 if 59<=n<=80 or 86<=n<=139 or 970<=n<=1009 or 1830<=n<=1854:
  h=im[295:635]
  r,g,b=(h[:,:,i].astype(int) for i in range(3))
  mask=((r-g>55)&(r>183)) if n<970 or n>1800 else ((b-r>30)&(b>180))
  box(n,'wipe',mask,0,295)
  if 86<=n<=139:box(n,'two',r[142:]<70,0,437)
 if 990<=n<=1009:box(n,'ready',im[1130:1280,:,1].astype(int)-im[1130:1280,:,0]>65,0,1130)
 if n in [105,138,495,657,1002,1169,1485,1635]:
  for i,(y,z) in enumerate([(220,255),(277,445),(445,636),(643,1350),(1450,1580)]):
   mask=(im[y:z,:,0]<70) if n not in [1002,1635] else (im[y:z,:,0]>112)
   box(n,'bands'+str(i),mask,0,y)
 if n in [0,40,75,138,495,657,1002,1169,1635,1865]:
  np.save(str(n),im)
p.wait()
