import math, random, wave,array
from pathlib import Path
import sys
sample_rate=24000;n=sample_rate*6
noise=random.Random(218019); y=z=0;s=[]
for k in range(n+48000):
 x=noise.uniform(-1,1);y+=.053*(x-y);z+=.0085*(x-z)
 if k>=48000:
  p=(k-48000)/n; slow=.54+.21*math.sin(2*math.pi*3*p)+.12*math.sin(2*math.pi*7*p+.72)
  s.append(.64*(y-z)+.16*slow*(x-y)+.20*z*(.7+.3*math.sin(2*math.pi*p)))
fade=7200
samples=s[fade:]
for k in range(fade):
 f=.5-.5*math.cos(math.pi*k/(fade-1))
 samples[-fade+k]=(1-f)*samples[-fade+k]+f*s[k]
gain=.43/max(abs(x) for x in samples)
v=array.array('h',(round(x*gain*32767) for x in samples))
if sys.byteorder=='big':v.byteswap()
with wave.open(str(Path(sys.argv[1])), 'wb') as w:
 w.setnchannels(1);w.setsampwidth(2);w.setframerate(sample_rate);w.writeframes(v.tobytes())
print('seconds',len(samples)/sample_rate,'peak',max(abs(x*gain) for x in samples),'loop_edge',abs(samples[0]-samples[-1])*gain)
