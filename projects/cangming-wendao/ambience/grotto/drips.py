"""Original synthesized 13-second stereo drip loop. No sampled media."""
import math,random,wave,struct,sys
rng=random.Random(71219); hz=24000; n=hz*13
left=[0.0]*n;right=[0.0]*n
for when,pitch,pan,vol in [(0.67,910,-.65,.59),(2.31,665,.42,.53),(3.18,1155,-.20,.31),(6.31,760,.55,.59),(8.77,1012,-.55,.54),(10.01,597,.55,.49),(11.14,1040,.18,.28)]:
 hit=[]
 for k in range(round(.42*hz)):
  t=k/hz;shape=min(1,t/.0017)*math.exp(-t*15.)
  phi=math.tau*(pitch*.75*t+pitch*.25*(1-math.exp(-29*t))/29)
  hit.append(vol*shape*(.59*math.sin(phi)+.19*math.sin(phi*1.86)+.13*(rng.random()*2-1)*math.exp(-t*89)))
 for delay,atten,place in [(0,1,pan),(.033,.23,-pan),(.081,.16,.32),(.147,.12,-.48),(.29,.08,.1),(.47,.05,-.3)]:
  g=round(hz*(when+delay));la=math.sqrt((1-place)/2);ra=math.sqrt((1+place)/2)
  for k,x in enumerate(hit):
   left[(g+k)%n]+=atten*la*x;right[(g+k)%n]+=atten*ra*x
with wave.open(sys.argv[1],'wb') as o:
 o.setparams((2,2,hz,n,'NONE','not compressed'))
 o.writeframes(b''.join(struct.pack('<hh',round(a*32000),round(b*32000)) for a,b in zip(left,right)))
