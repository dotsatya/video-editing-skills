from scipy.io import wavfile
from scipy.signal import stft,find_peaks
import numpy as np
fs,x=wavfile.read("wave.wav")
x=x.astype(float)/32768
f,t,d=stft(x,fs,nperseg=2048,noverlap=1828)
D=20*np.log10(1e-8+abs(d))
for l,h in [(900,6000),(300,900)]:
 a,b=np.searchsorted(f,[l,h]); peaks=[]
 for i in range(a,b):
  mask=(D[i]>-48)&(D[i]>=D[i-1])&(D[i]>=D[i+1])
  breaks=np.where(np.diff(np.where(mask)[0])>3)[0]+1
  for z in np.split(np.where(mask)[0],breaks):
   if len(z)>17 and max(D[i,z])>-42:peaks.append((round(t[z[0]],3),round(t[z[-1]],3),round(f[i]),round(max(D[i,z]))))
 print(peaks[:60])
