import numpy as np,subprocess as sp,csv
p=sp.Popen(['ffmpeg','-v','error','-i','in.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE)
def bbox(mask,xo=0,yo=0):
 from scipy import ndimage
 labels,num=ndimage.label(mask,np.ones((3,3)))
 if num==0:return ['']*5
 y,x=np.where(labels==(1+np.argmax(np.bincount(labels.ravel())[1:])))
 return [x.min()+xo,y.min()+yo,x.max()+xo,y.max()+yo,len(x)] if len(x)>6 else ['']*5
with open('15-motion.csv','w') as out:
 w=csv.writer(out)
 w.writerow(['frame','t','part','feature','x0','y0','x1','y1','area_px','iris_y_top','iris_y_bottom'])
 for n in range(1524):
  a=np.frombuffer(p.stdout.read(1080*1920*3),np.uint8).reshape(1920,1080,3)
  def reg(title,feature,bb,top='',bottom=''):w.writerow([n,round(n/60,6),title,feature,*bb,top,bottom])
  if 2<=n<=70:
   line=a[:,533:548,0].mean(1)>140
   up=np.where(line[:490])[0]
   lo=np.where(line[620:])[0]+620
   if n<=12:lo=lo[lo>int({2:1500,3:1200,4:1200,5:1100,6:1000,7:965,8:950,9:920,10:900,11:875,12:815}[n])]
   if n>=13:lo=lo[lo>(750 if n<16 else (715 if n<20 else 690 if n<33 else 655))]
   reg('opening','centerline rim',['']*5,up[-1] if up.size else '',lo[0] if lo.size else '')
  if 8<=n<=25:
   r,g,b=a[693:1050].transpose(2,0,1)
   reg('opening','largest bright area',bbox((g>169)&(b>152)&(r>176),0,693))
  if 514<=n<=558:
   r,g,b=a[524:1250].transpose(2,0,1)
   reg('five rows','red line',bbox((r>130)&(g<97)&(b<110),0,524))
  if 1370<=n<=1523:
   for f,lo,hi in [('top mark',45,480),('main orange',610,1030),('button',970,1450)]:
    if f=='button' and n<1389:continue
    if f=='button':lo=1040 if n<1440 or n>1455 else 965
    if f=='main orange' and 1440<=n<=1455:hi=965
    r,g,b=a[lo:hi].transpose(2,0,1)
    mask=(r>235)&(g>65)&(g<152)&(b<60)
    if f=="button":
     yy,xx=np.where(mask)
     reg("closing",f,[xx.min(),yy.min()+lo,xx.max(),yy.max()+lo,len(xx)] if len(xx)>10 else [""]*5)
    else:reg("closing",f,bbox(mask,0,lo))
   if n>1410:
    r,g,b=a[976:,500:].transpose(2,0,1)
    mask=(r>200)&(g>200)&(b>200)
    if n<1439 or n>1456:mask[:82]=False
    reg('closing','cursor',bbox(mask,500,976))
assert p.wait()==0
