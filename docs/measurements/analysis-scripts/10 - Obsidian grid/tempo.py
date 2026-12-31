import numpy as np
from scipy.io.wavfile import read
from scipy.signal import stft,find_peaks,correlate
for name in ['wave','side']:
 fs,x=read(name+'.wav');x=x.astype(float)/32768
 print(name,20*np.log10(np.std(x)))
 f,t,d=stft(x,fs,nperseg=2048,noverlap=1828)
 for lo,hi in [(0,17000),(0,110),(7000,17000)]:
  z=abs(d[(f>=lo)&(f<=hi)]); a=np.diff(np.log(1+300*z),axis=1).clip(0).mean(axis=0)
  a-=a.mean()
  c=correlate(a,a)[a.size-1:]; c/=c[0]
  ids=find_peaks(c,distance=6)[0];best=sorted([(round(float(c[i]),2),round(60*fs/(i*220),2).item()) for i in ids if 55<i<195],reverse=True)
  print(lo, best[:4])
