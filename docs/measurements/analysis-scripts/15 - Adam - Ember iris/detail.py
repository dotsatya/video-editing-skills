exec(open('anchors.py').read().split('for n in [22')[0])
for n in [22,69,232,519,1069,1173,1523]:
 im=img(n)
 if n==232 or n==1523:
  print('face',n)
  for y in (range(371,683,32) if n==232 else range(788,1023,22)):
   x=260 if n==232 else 230
   print(x,y,hexcol(np.median(im[y-4:y+4,x-4:x+4],axis=(0,1))))
 if n in [519,1069,1173]:
  for y in {519:[760,999,1210],1069:[827,965,1100],1173:[670,908,1183]}[n]:
   print(n,y,groups(np.where(im[y,:,2]>10)[0],20)[:4])
for n in [2,3,4,5,6,7,8,10,12,16,22,69,296,441,713,962,1294]:
 im=img(n)
 print(n, [list(map(int,el)) for el in groups(np.where(im[:,540,0]>140)[0],4)][:7])
import csv,itertools
data=list(csv.DictReader(open('15-color.csv')))
for k in ['bright_pct','orange_pct','red_pct','violet_pct']:
 print(k,[(a[0],a[-1]) for x,b in itertools.groupby(range(len(data)),lambda i:float(data[i][k])>0.06) if x and len(a:=list(b))>1][:45])
print('Dark', [(a[0],a[-1]) for x,b in itertools.groupby(range(len(data)),lambda i:float(data[i]['black_pct'])>99) if x and (a:=list(b))])
print('end',[(i,data[i]['orange_y'],data[i]['orange_y2'],data[i]['orange_x']) for i in range(1438,1462,2)])
