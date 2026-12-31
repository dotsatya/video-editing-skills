import subprocess as sp, numpy as np,csv
def hexish(x):return '#%02X%02X%02X'%tuple(np.array(x).astype(int))
p=sp.Popen(['ffmpeg','-v','error','-i','in.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE)
def rect(mask,o):
 y,x=np.where(mask)
 if len(x)<8:return ['']*6
 return (x.min(),y.min()+o,x.max(),y.max()+o,len(x),int(np.percentile(im[y+o,x,0],95)))
with open('measure2.csv','w') as out:
 w=csv.writer(out);w.writerow(['frame','time']+[item+axis for item in ['chip','line1','line2','mint','card'] for axis in ['_x','_y','_ex','_ey','_px','_95']])
 for n in range(2448):
  im=np.frombuffer(p.stdout.read(720*1280*3),np.uint8).reshape(1280,720,3)
  l=im[:,:,0]
  outrow=[n,round(n/60,5)]
  for lo,hi in [(150,197),(198,248),(248,300)]:
   outrow+=list(rect(l[lo:hi]>120,lo))
  h=im[360:1100:1,:]
  mint=(h[:,:,1]>144)&(h[:,:,0]<116)&(h[:,:,2]>106)
  outrow+=list(rect(mint,360))
  outrow+=list(rect(l[315:1140]>214,315))
  w.writerow(outrow)
  if n in [0,48,168,480,552,816,1320,1464,1896,2016,2424]:
   print(n,*(hexish(np.median(im[y:y+32,x:x+32],axis=(0,1))) for x,y in [(0,8),(380,50),(16,690),(380,1210)]),hexish(np.median(h[mint],axis=0)) if mint.sum()>35 else '')
   if n in [480,1464,1896]:
    c=im[(im.max(axis=2).astype(float)-im.min(axis=2)>60)]
    cc,k=np.unique(c,axis=0,return_counts=True)
    print('saturated',*[hexish(i) for i in cc[k.argsort()[-5:]]])
   np.save(str(n),im)
p.wait()
