from pathlib import Path
from array import array
from math import sin,tau
from random import Random
import wave,sys
rate=22050;n=rate*5;r=Random(251220)
seed=[r.uniform(-1,1) for _ in range(n)]
def smooth(seq,d):
 a=0
 for s in seq+seq: a+=(s-a)*d
 out=[]
 for s in seq:
  a+=(s-a)*d;out.append(a)
 return out
fast=smooth(seed,.081);slow=smooth(seed,.012);air=smooth(seed,.24)
buf=array('h',(int(max(-.99,min(.99, (.62*fast[i]-.60*slow[i]+.085*air[i])*(.69+.18*sin(tau*i/n-.4)+.12*sin(2*tau*i/n+1.5))))*32767) for i in range(n)))
assert max(abs(x) for x in buf)<18000 and sum(x*x for x in buf)/n>20000
if sys.byteorder!='little':buf.byteswap()
with wave.open(str(Path('palace-terrace-wind.wav')),'wb') as f:
 f.setparams((1,2,rate,0,'NONE','not compressed'));f.writeframes(buf.tobytes())
