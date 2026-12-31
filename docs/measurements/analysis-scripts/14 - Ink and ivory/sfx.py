import numpy as np
from scipy.io.wavfile import read
from scipy.signal import stft,find_peaks,sosfilt,butter,correlate
fs,x=read('wave.wav');x=x.astype(float)/32768
def stats(x,sr):
 f,t,d=stft(x,sr,nperseg=1024,noverlap=804)
 for a,b in [(5.32,5.75),(13.94,14.35),(23.53,23.91),(25.9,26.42),(32.98,33.35),(35.58,36.01),(43.35,43.93),(46.85,48.25),(51.57,51.95),(61.07,61.64)]:
  m=abs(d[:,(t>=a)&(t<b)])
  idx=m[:105].argmax(axis=0)
  print(a,' '.join(str(round(f[i])) if np.max(m[:,j])>.004 else '-' for j,i in enumerate(idx) if j%5==0))
stats(x,fs)
for mode in ['highpass','lowpass']:
 y=sosfilt(butter(5,1900 if mode=='highpass' else 420,mode,fs=fs,output='sos'),x)
 for a in [5.52,14.07,23.65,26.07,33.17,35.78,43.56,47.35,47.69,47.98,51.78,61.25]:
  w=y[int(fs*a):int(fs*(a+.075))]
  n=len(w);energy=np.cumsum(np.r_[0,y**2]);c=correlate(y,w,mode='valid',method='fft')/np.sqrt((energy[n:]-energy[:-n])*sum(w**2)+1e-12)
  peaks=find_peaks(c,height=0.45,distance=fs*.18)[0];matches=sorted([(round(float(c[j]),2),round(j/fs,3)) for j in peaks if abs(j/fs-a)>.18],reverse=True)[:8]
  if matches:print(mode,a,matches)
