"""Original synthesized stone latch and rising door, no external samples."""
import math, random, struct, wave, sys
from pathlib import Path
randomizer=random.Random(12191715)
hz=24000
body=bytearray(); low=slow=0
for i in range(round(hz*.68)):
    t=i/hz
    x=randomizer.uniform(-1,1)
    low+=.18*(x-low); slow+=.036*(x-slow)
    latch=math.exp(-t*28)*(.58*math.sin(2*math.pi*572*t)+.42*(x-low))
    a=max(0,t-.055)
    rise=min(1,a/.029)*max(0,min(1,(.58-t)/.12))
    roll=.70*(low-slow)+.19*math.sin(2*math.pi*(96+13*a)*a)+.11*math.sin(2*math.pi*183*a)
    b=max(0,t-.54)
    settle=(.21*math.sin(2*math.pi*127*b)+.24*(low-slow))*math.exp(-b*34) if b else 0
    v=(.38*latch+.63*rise*roll+settle)*min(1,t/.005)*min(1,max(0,(.68-t)/.025))
    body.extend(struct.pack("<h",round(26000*max(-1,min(1,v)))))
with wave.open(str(Path(sys.argv[1])),"wb") as f:
    f.setparams((1,2,hz,0,"NONE","not compressed"));f.writeframes(body)
