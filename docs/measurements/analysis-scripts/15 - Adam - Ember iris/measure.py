import csv,numpy as np,subprocess as sp
p=sp.Popen(['ffmpeg','-v','error','-i','in.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE)
def chroma(im):return '#%02X%02X%02X'%tuple(np.median(im.reshape(-1,3),axis=0).astype(int))
def measure(mask):
 y,x=np.where(mask)
 if len(y)<3:return [round(len(y)/mask.size*100,4)]+['']*6
 return [round(len(y)/mask.size*100,4),x.min()*4,y.min()*4,x.max()*4,y.max()*4,round(x.mean()*4,1),round(y.mean()*4,1)]
with open('15-color.csv','w') as out:
 w=csv.writer(out);w.writerow(['frame','t','mean_Y709','p95_Y709','black_pct']+[item+axis for item in ['bright','orange','red','violet'] for axis in ['_pct','_x','_y','_x2','_y2','_cx','_cy']])
 for n in range(1524):
  im=np.frombuffer(p.stdout.read(1080*1920*3),np.uint8).reshape(1920,1080,3)
  rgb=im[::4,::4,:];r,g,b=rgb.transpose(2,0,1)
  yv=r*.2126+g*.7152+b*.0722
  orange=(r>184)&(g>66)&(g<177)&(b<85)&(r>g*1.45)
  red=(r>184)&(g<66)&(b<105)
  violet=(b>84)&(b>r*1.18)&(b>g*1.1)
  white=(b>162)&(r>194)&(g>178)
  w.writerow([n,round(n/60,6),round(yv.mean(),2),round(np.percentile(yv,95),2),round((yv<12).mean()*100,2)]+measure(white)+measure(orange)+measure(red)+measure(violet))
  if n in [2,3,4,5,6,7,8,10,12,16,22,33,69,102,110,118,129,139,165,210,232,254,296,334,390,419,441,470,519,557,570,582,631,663,684,713,778,812,843,866,912,931,938,962,1009,1069,1099,1173,1226,1294,1306,1318,1346,1371,1400,1426,1439,1447,1454,1471,1523]:
   print(n,chroma(rgb[:24,:24]),*(chroma(rgb[m]) if m.sum()>8 else '-' for m in [orange,red,violet,white]),flush=True)
   np.save(str(n),im)
assert not p.stdout.read(1)
assert p.wait()==0
