import math, random, struct, sys, wave
rng=random.Random(10487)
rate=24000
out=bytearray()
last=0
for i in range(7200):
    t=i/rate
    white=rng.uniform(-1,1)
    band=white-last*.77
    last=white
    def pulse(center,span):
        return math.exp(-((t-center)/span)**2)
    envelope=(.23*pulse(.068,.024)+.14*pulse(.153,.036)+.055*pulse(.226,.030))*min(t/.015,1,(.30-t)/.027)
    sample=int(32767*envelope*band)
    out.extend(struct.pack('<h',sample))
with wave.open(sys.argv[1],'wb') as w:
    w.setparams((1,2,rate,0,'NONE','not compressed'))
    w.writeframes(out)
