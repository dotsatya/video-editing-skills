import numpy as np,subprocess as sp,csv
from scipy.signal import find_peaks
s=44100
x=np.frombuffer(sp.check_output(['ffmpeg','-loglevel','error','-i','in.mp4','-vn','-ar','44100','-ac','2','-f','f32le','-']),np.float32).reshape(-1,2)
mono=x.mean(1);side=.5*(x[:,0]-x[:,1])
def db(x):return np.round(10*np.log10(np.maximum(1e-12,x)),2)
print('correlation',np.corrcoef(*x.T)[0,1], 'level mid/side',db(np.mean(mono**2)),db(np.mean(side**2)))
N=1764; hop=441; win=np.hanning(N)
def spect(x):
 sig=np.lib.stride_tricks.sliding_window_view(np.pad(x,N//2),N)[::hop]
 return np.abs(np.fft.rfft(sig*win,axis=1))*(2/(N*sum(win**2)))**.5
fft=spect(mono);sd=spect(side)
freq=np.fft.rfftfreq(N,1/s)
def features(u):
 return np.array([db((u[:,(freq>=a)&(freq<b)]**2).sum(1)) for a,b in [(0,150),(150,500),(500,4500),(4500,16000),(0,22050)]]).T
vals=features(fft);sv=features(sd);flux=np.maximum(0,np.diff(fft,axis=0,prepend=fft[0:1])).sum(1)
with open('15-sound.csv','w') as out:
 w=csv.writer(out);w.writerow(['center_s','low_0_150','lowmid_150_500','mid_500_4500','high_4500_16k','mid_total','side_total','flux','strongest_Hz'])
 for i in range(len(vals)):w.writerow([i/100,*vals[i],sv[i,-1],round(flux[i],5),freq[fft[i].argmax()]])
for name,r,cut in [('bass',vals[:,0],-27),('treble',vals[:,3],-37),('side',sv[:,-1],-38),('onsets',flux,.17)]:
 ids=find_peaks(r,height=cut,distance=15)[0];print(name, ' '.join(f'{n/100}:{r[n]:.1f}' for n in ids))
for start,end in [(2.75,3.65),(9.4,10),(14.25,15.6),(18,18.8),(20.2,22.9),(23.4,25.45)]:
 for i in range(int(start*100),int(end*100),8):
  print(round(i/100,3),' '.join(str(round(q)) for q in vals[i]),round(sv[i,-1]),int(freq[fft[i,10:].argmax()+10]))
