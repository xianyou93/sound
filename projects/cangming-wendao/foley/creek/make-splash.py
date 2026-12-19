"""Original synthetic stream footstep. No third-party samples."""
from math import exp, sin, tau
from pathlib import Path
from random import Random
import struct,sys,wave
out=Path(sys.argv[1]);sr=24000
r=Random(661);prev=0.;slow=0.;frames=[]
drops=[(.018+r.random()*.22,700+r.random()*2900,.024+r.random()*.046,.012+r.random()*.028) for _ in range(45)]
for i in range(int(sr*.31)):
 t=i/sr;n=r.uniform(-1,1);prev+=.36*(n-prev);slow+=.055*(n-slow)
 body=(prev-slow)*(.58*exp(-23*t)+.24*exp(-((t-.083)/.044)**2))*(1-exp(-280*t))
 for on,hz,amp,decay in drops:
  x=t-on
  if x>0:body+=amp*(1-exp(-315*x))*exp(-x/decay)*sin(tau*hz*(x-.76*x*x))
 frames.append(body*min(1,max(0,(.31-t)/.018)))
peak=max(abs(x) for x in frames)
with wave.open(str(out),'wb') as w:
 w.setparams((1,2,sr,0,'NONE','not compressed'))
 w.writeframes(struct.pack(f'<{len(frames)}h',*(int(x/peak*16500) for x in frames)))
