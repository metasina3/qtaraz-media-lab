"""Non-musical Foley for QTaraz. Timings in seconds. No external samples."""
from pathlib import Path
import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io.wavfile import write
sr=48000
def sample(t,dur,kind,db,pan=0):
 n=round(dur*sr)
 x=np.arange(n)/sr
 u=x/dur
 noise=rng.normal(size=n)
 def filt(lo,hi):return sosfilt(butter(3,[lo,hi],fs=sr,btype='bandpass',output='sos'),noise)
 if kind=='scan':
  y=np.sin(2*np.pi*x*1620)*np.sin(np.pi*u)**.66
 elif kind=='swipe':
  y=(filt(230,2050)+filt(3000,7700)*.16)*np.sin(u*np.pi)**2
 elif kind=='paper':
  y=(filt(2900,7800)*.52+filt(490,1970))*np.sin(u*np.pi)**.9*(1+.69*np.cos(x*169))
 elif kind=='roll':
  y=(filt(320,1250)+.21*filt(3200,6320))*(.21+np.maximum(0,np.cos(195*x))**6)*np.sin(u*np.pi)**.38
 elif kind=='click':
  y=(filt(300,2150)*.96+filt(3200,6500)*.29)*np.exp(-u*10)
 elif kind=='box':
  y=(filt(130,440)+.18*filt(800,2400))*np.exp(-u*6)
 else:y=filt(100,790)*np.sin(u*np.pi)**2
 y*=np.minimum(1,x*470)*np.minimum(1,(dur-x)*380)
 y=y*10**(db/20)/(max(abs(y))+1e-10)
 k=round(t*sr)
 buf[k:k+n]+=y[:,None]*np.sqrt([1-pan,1+pan])
for i,duration in [(7,20),(8,24)]:
 rng=np.random.default_rng(1284+i)
 buf=np.zeros((sr*duration,2))
 if i==7:
  sample(.015,.51,'swipe',-22)
  sample(.82,.28,'box',-19)
  sample(2.58,.74,'swipe',-20,.35)
  sample(3.43,.092,'scan',-25)
  sample(5.48,.61,'swipe',-25,-.2)
  sample(6.5,.57,'swipe',-18)
  for j in range(3):
   sample(7.46+j*.79,.28,'box',-20+.8*j,.20*(j-1))
   sample(7.57+j*.79,.10,'click',-21,.20*(j-1))
  sample(10.27,.64,'paper',-24,.28)
  sample(11.45,2.44,'roll',-26,.26)
  sample(14.20,.62,'paper',-22)
  sample(14.81,.95,'swipe',-21)
  for t in (15.54,16.12,16.69):sample(t,.16,'click',-21)
  sample(19.44,.45,'swipe',-25)
 else:
  for j in range(4):
   sample(.28+.40*j,.22,'box',-23,.22*(-1)**j)
   sample(2.44+.42*j,.89,'swipe',-24,.32*(-1)**j)
   sample(4.79+.84*j,.14,'click',-19,.22*(-1)**j)
   sample(8.67+.34*j,.25,'box',-22,.16*(-1)**j)
   sample(16.03+.41*j,1.18,'swipe',-23,.23*(-1)**j)
   sample(18.36+.36*j,.3,'box',-22)
  sample(6.65,1.45,'paper',-26)
  sample(11.17,1.6,'air',-23)
  sample(14.61,1.18,'paper',-28)
  sample(21.86,1.55,'air',-24)
 for j in np.arange(0,duration-2,1.4):sample(j,2,'air',-43)
 dest=next((Path(__file__).resolve().parents[1]/'concepts').glob(f'0{i}*/output'))
 write(dest/'effects-v01.wav',sr,(np.clip(buf,-1,1)*32767).astype('int16'))
