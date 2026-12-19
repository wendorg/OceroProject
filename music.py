"""Render a 16-bar chiptune loop at 144 BPM."""
import math, random, wave, array
rate = 24000
step = 5000
rng = random.Random(42)
bars = [
 (48,4,'76 79 0 84 83 79 76 0'),
 (43,4,'74 0 79 81 83 0 81 79'),
 (45,3,'76 81 84 0 88 84 83 81'),
 (41,4,'79 0 77 76 72 0 74 0'),
 (48,4,'76 79 0 84 86 84 79 76'),
 (40,3,'83 0 79 83 86 0 88 86'),
 (41,4,'84 81 77 0 81 84 86 0'),
 (43,4,'83 0 79 0 74 77 79 83'),
 (45,3,'88 0 84 81 0 84 88 91'),
 (40,3,'86 83 79 0 83 0 86 83'),
 (41,4,'84 0 81 84 89 88 86 84'),
 (48,4,'79 0 76 79 84 0 0 79'),
 (38,3,'81 77 74 77 81 0 84 81'),
 (43,4,'83 79 0 83 86 0 89 86'),
 (48,4,'88 0 84 79 76 79 84 0'),
 (43,4,'86 83 79 0 74 0 77 74')]
samples = [0.] * (len(bars)*8*step)
def tone(pos,note,length,gain,duty=0):
    if not note: return
    freq=440*2**((note-69)/12)/rate
    for i in range(length):
        phase=(freq*i)%1
        v=(float(phase<duty)-duty) if duty else 1-4*abs(phase-.5)
        samples[pos+i]+=gain*v*min(i/90,1,(length-i)/450)*(1-.5*i/length)
for bar,(root,third,melody) in enumerate(bars):
    notes=list(map(int,melody.split()))
    for beat,n in enumerate(notes):
        pos=(bar*8+beat)*step
        tone(pos,n,8200 if beat<7 and not notes[beat+1] else 3880,.34,.25)
        tone(pos,root+[0,12,7,12,0,12,7,7][beat]-12,4400,.26 if beat%2==0 else .15)
        if beat%2:
            for j,offset in enumerate([third,7,12]):
                tone(pos+j*1250,root+12+offset,1140,.12,.5)
        for i in range(2600):
            t=i/rate
            if beat in (0,4):
                samples[pos+i]+=.25*math.sin(2*math.pi*(62*t+3*(1-math.exp(-60*t))))*math.exp(-35*t)
            samples[pos+i]+=rng.uniform(-1,1)*(.14*math.exp(-32*t) if beat in (2,6) else .065*math.exp(-130*t))
assert max(map(abs,samples))<1
with wave.open('assets/shine.wav','wb') as out:
    out.setparams((1,2,rate,0,'NONE','NONE'))
    out.writeframes(array.array('h',(int(v*30000) for v in samples)).tobytes())
