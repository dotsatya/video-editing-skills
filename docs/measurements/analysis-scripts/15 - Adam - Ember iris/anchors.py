import numpy as np
def img(n):return np.load(str(n)+'.npy')
def hexcol(c):return '#%02X%02X%02X'%tuple(np.round(c).astype(int))
def groups(a,d=15):
 return [(v[0],v[-1]) for v in np.split(a,np.where(np.diff(a)>d)[0]+1) if len(v)]
for n in [22,69,102,110,118,129,165,210,232,296,334,390,419,441,470,519,557,570,631,663,684,713,812,843,866,912,962,1009,1069,1173,1226,1294,1400,1439,1447,1454,1471,1523]:
 im=img(n);r,g,b=im.transpose(2,0,1)
 fg=((r>184)&(g>175)&(b>155))|((r>235)&(g<150)&(b<60))|((r>190)&(g<57)&(b<110))|(b>120)
 print(n,' '.join('%s-%s/%s-%s'%(xx.min(),xx.max(),j,k) for j,k in groups(np.where(fg.sum(axis=1)>6)[0]) if len(xx:=np.where(fg[j:k+1].sum(axis=0)>2)[0])>2))
for n in [2,3,4,5,6,7,8,10,12,16,22,69,102,110,129,296,441,713,931,962,1294]:
 im=img(n)
 print('rim',n,groups(np.where(im[:,540,0]>245)[0],4)[:9])
for n in [22,296,713,962]:
 im=img(n)
 for y in [int({22:600,296:1030,713:960,962:877}[n])]:
  print('line',n,[(i,hexcol(np.median(im[y-4:y+4,i-3:i+4],axis=(0,1)))) for i in range(10,550,35)])
for n in [232,419,519,843,962,1069,1173,1523]:
 im=img(n); r,g,b=im.transpose(2,0,1)
 print(n,'median',*[hexcol(np.median(im[m],axis=0)) if m.sum()>40 else '-' for m in [(r>245)&(g<150)&(b<45),(r>205)&(g<65)&(b<100), (b>180)&(b>g*1.12), (r>235)&(g>230)&(b>220)]])
 if n in [519,1069,1173]:
  print('sample',*[hexcol(im[y,x]) for x,y in [(773,813),(803,998),(608,1040),(502,1325),(433,1199)]])
