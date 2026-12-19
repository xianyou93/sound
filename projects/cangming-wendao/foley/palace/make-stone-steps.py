"""Original deterministic short paver footsteps. No sampling or third-party inputs."""
from pathlib import Path
import sys, wave, math, random, struct
dest=Path(sys.argv[1]);dest.mkdir(parents=True,exist_ok=True)
rate=24000
for number,(seed,heel,mode) in enumerate([(6142,93,480),(2301,108,524)],1):
    rng=random.Random(seed);frames=[];low=0.;prev=0.
    for i in range(int(.235*rate)):
        t=i/rate
        n=rng.uniform(-1,1);low+=.24*(n-low)
        contact=(1-math.exp(-t*1900))*math.exp(-t*76)
        foot=max(0,t-.027)
        toe=(1-math.exp(-foot*480))*math.exp(-foot*56)
        tap=(math.sin(2*math.pi*heel*t)*.28+math.sin(2*math.pi*mode*t)*.086+(low-prev)*.56)*contact
        scuff=(low*.21+math.sin(2*math.pi*173*foot)*.12)*toe
        prev=low
        signal=(tap+scuff)*max(0,min(1,(.235-t)*65))
        frames.append(int(32767*signal))
    with wave.open(str(dest/f"palace-step-{number}.wav"),"wb") as f:
        f.setparams((1,2,rate,0,"NONE","not compressed"));f.writeframes(struct.pack("<"+"h"*len(frames),*frames))
