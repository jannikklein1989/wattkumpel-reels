import numpy as np, scipy.signal as ss, wave
SR=48000; rng=np.random.default_rng(3)
def t(d): return np.arange(int(d*SR))/SR
def env(d,a=.005,dec=.3,s=0.,r=None):
    x=t(d); e=np.minimum(x/a,1.0)*np.exp(-np.maximum(x-a,0)/dec)
    if s: e=np.maximum(e, s*np.minimum(x/a,1))
    if r: e*=np.clip((d-x)/r,0,1)
    return e
def note(n): return 440*2**((n-69)/12)
def bell(f,d=1.2,dec=.5,amp=1):
    x=t(d); m=np.sin(2*np.pi*f*3.5*x)*np.exp(-x/0.15)*2.2
    return amp*np.sin(2*np.pi*f*x+m)*env(d,.002,dec)
def pluck(f,d=.8,dec=.25,amp=1,bright=6):
    x=t(d); s=sum(np.sin(2*np.pi*f*k*x)/k**1.3*np.exp(-x*k*bright/6) for k in range(1,8))
    return amp*s*env(d,.003,dec)
def marimba(f,d=.9,amp=1):
    x=t(d); return amp*(np.sin(2*np.pi*f*x)+.35*np.sin(2*np.pi*f*4*x)*np.exp(-x/.04))*env(d,.002,.28)
def saw(f,x,det=0):
    return sum(np.sin(2*np.pi*f*(1+det)*k*x)/k for k in range(1,25) if f*k<16000)
def lp(sig,fc): b,a=ss.butter(2,min(fc,20000)/(SR/2)); return ss.lfilter(b,a,sig)
def hp(sig,fc): b,a=ss.butter(2,fc/(SR/2),'high'); return ss.lfilter(b,a,sig)
def bp(sig,f,q=2): b,a=ss.butter(2,[f/(1+1/q)/(SR/2),f*(1+1/q)/(SR/2)],'band'); return ss.lfilter(b,a,sig)
def noise(d): return rng.standard_normal(int(d*SR))
def thump(f0=90,d=.35,amp=1):
    x=t(d); ph=2*np.pi*np.cumsum(f0*(1+2.5*np.exp(-x/.03)))/SR; return amp*np.sin(ph)*env(d,.002,.11)
def zap(d=.12,amp=.5):
    x=t(d); ph=2*np.pi*np.cumsum(3000*np.exp(-x/.03)+200)/SR; return amp*np.sign(np.sin(ph))*0.3*env(d,.001,.035)
def click(amp=.6): return amp*hp(noise(.02),2000)*env(.02,.0005,.004)
def place(buf,sig,at,pan=0.):
    i=int(at*SR); n=min(len(sig),len(buf)-i)
    buf[i:i+n,0]+=sig[:n]*(1-pan)*.5*1.4; buf[i:i+n,1]+=sig[:n]*(1+pan)*.5*1.4
def reverb(buf,wet=.22,dec=1.2):
    ir_t=t(dec*1.5); irL=noise(len(ir_t)/SR)*np.exp(-ir_t/(dec/6.9)); irR=noise(len(ir_t)/SR)*np.exp(-ir_t/(dec/6.9))
    irL=lp(irL,6000); irR=lp(irR,6000)
    out=buf.copy(); L=ss.fftconvolve(buf[:,0],irL)[:len(buf)]; R=ss.fftconvolve(buf[:,1],irR)[:len(buf)]
    L/=np.abs(L).max()+1e-9; R/=np.abs(R).max()+1e-9; m=np.abs(buf).max()
    out[:,0]+=wet*L*m; out[:,1]+=wet*R*m; return out
def save(name,buf):
    buf=buf/ (np.abs(buf).max()+1e-9)*0.89
    fade=int(.05*SR); buf[-fade:]*=np.linspace(1,0,fade)[:,None]
    with wave.open(f'/tmp/slogo/{name}.wav','wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((buf*32767).astype('<i2').tobytes())
def new(d): return np.zeros((int(d*SR),2))
C5,E5,G5,C6,D5,A4,G4,F5,E6,G6=[note(n) for n in (72,76,79,84,74,69,67,77,88,91)]

# 01 Watt-Puls: 2 elektrische Herzschläge + heller Punkt-Ping
b=new(2.0)
for at in (0,.32): place(b,thump(80,.4),at); place(b,zap(.12,.6),at+.005,.3*(1 if at else -1))
place(b,bell(E6,1.5,.55,.9),.75); place(b,bell(C6,1.5,.5,.45),.75,-.2); place(b,thump(55,.5,.6),.75)
save('01-watt-puls',reverb(b,.28))
# 02 Einschalten: Relais-Klick, Brummen schwillt an, löst in Dur-Akkord
b=new(2.4); x=t(1.1)
hum=sum(np.sin(2*np.pi*(100*k)*(1+.6*x**2)*x)/k for k in (1,2,3,4))*np.minimum(x/1.0,1)**2*.5
place(b,click(.9),0); place(b,hum*np.clip((1.1-x)/.05,0,1),.05)
for f,p in ((C5,-.3),(E5,0),(G5,.3),(C6,0)): place(b,pluck(f,1.3,.55,.5),1.12,p)
place(b,thump(65,.5,.8),1.12)
save('02-einschalten',reverb(b,.3))
# 03 Sonnenaufgang: aufsteigendes Arpeggio, Schimmer
b=new(2.2)
for i,(f) in enumerate((C5,E5,G5,C6,E6)): place(b,marimba(f,.9,.8),i*.11,(i-2)*.2)
x=t(1.2); sh=sum(np.sin(2*np.pi*f*x) for f in (C6*2,E6*2,G6*2))*env(1.2,.25,.4)*.12
place(b,sh,.55); place(b,bell(G6,1.2,.45,.35),.55)
save('03-sonnenaufgang',reverb(b,.32,1.6))
# 04 Kumpel-Pfiff: freundlicher Zwei-Ton-Pfiff (G -> C) + Klick
b=new(1.8)
def whistle(f0,f1,d):
    x=t(d); f=f0+(f1-f0)*np.clip(x/.06,0,1); vib=1+.006*np.sin(2*np.pi*6*x)
    s=np.sin(2*np.pi*np.cumsum(f*vib)/SR)+.15*bp(noise(d),f0*1.0,3)/3
    return s*env(d,.03,10,0,.08)*.7
place(b,whistle(note(79)*2,note(79)*2,.28),.0); place(b,whistle(note(81)*2,note(84)*2,.55),.36)
place(b,pluck(C5,1.0,.4,.5),.36); place(b,thump(70,.35,.5),.36)
save('04-kumpel-pfiff',reverb(b,.25))
# 05 Ladebalken: beschleunigende Ticks, voll -> Ding-Akkord
b=new(2.3); at=0; gap=.16; k=0
while at<1.05:
    place(b,bell(note(84+ (k%3)*2),.2,.05,.35),at,(k%2-.5)*.4); at+=gap; gap=max(gap*.85,.045); k+=1
for f in (C6,E6,G6): place(b,bell(f,1.4,.6,.5),1.12)
place(b,thump(60,.5,.7),1.12)
save('05-ladebalken',reverb(b,.28))
# 06 Funke: Knistern, Whoosh, warmer Bass + Bell
b=new(2.2)
for i in range(14): place(b,click(rng.uniform(.3,.9)),rng.uniform(0,.35),rng.uniform(-.8,.8))
place(b,zap(.15,.7),.36); x=t(.5); place(b,bp(noise(.5),1500,1.5)*np.sin(np.pi*x/.5)**2*.6,.3)
place(b,thump(55,.8,1.0),.75); place(b,bell(G5,1.4,.6,.7),.75); place(b,bell(D5,1.4,.6,.4),.75,.3)
save('06-funke',reverb(b,.3))
# 07 Drei Töne "watt-kum-pel" + Punkt
b=new(2.1)
for i,f in enumerate((G5,E5,C6)): place(b,bell(f,1.0,.4,.8),i*.2,(i-1)*.3)
place(b,pluck(C5/2,1.2,.45,.9),.72); place(b,thump(65,.4,.6),.72); place(b,bell(E6,1.2,.5,.35),.72)
save('07-drei-toene',reverb(b,.3))
# 08 Synth-Swell: Pad öffnet sich, endet mit Hit
b=new(2.4); x=t(1.2)
pad=(saw(note(60),x,.003)+saw(note(64),x,-.004)+saw(note(67),x,.002))*.15
pad=np.array([0.0]) if False else pad
fc=300+6000*(x/1.2)**2
# zeitvariabler LP grob in Blöcken
out=np.zeros_like(pad); blk=2400
for i in range(0,len(pad),blk): out[i:i+blk]=lp(pad[max(0,i-blk):i+blk],fc[min(i,len(fc)-1)])[-len(pad[i:i+blk]):]
place(b,out*np.minimum(x/1.1,1),0); place(b,thump(55,.6,1.0),1.2); place(b,zap(.1,.4),1.2)
for f in (C5,G5,E6): place(b,bell(f,1.1,.45,.45),1.2)
save('08-synth-swell',reverb(b,.3))
# 09 Digital: kurze Bleeps-Melodie, modern
b=new(1.9)
def bleep(f,d=.09,amp=.5):
    x=t(d); return amp*np.sign(np.sin(2*np.pi*f*x))*.5*env(d,.002,.06)
for i,(f) in enumerate((C6,G5,E6,C6,G6)): place(b,lp(bleep(f,.1),7000),i*.09,(i%2-.5)*.5)
place(b,pluck(C5,1.2,.5,.8),.5); place(b,thump(60,.4,.7),.5); place(b,bell(G6,1.0,.4,.3),.5)
save('09-digital',reverb(b,.25))
# 10 Puls + Stille + tiefer Punkt
b=new(2.3); x=t(.9)
hum=(np.sin(2*np.pi*100*x)+.5*np.sin(2*np.pi*200*x)+.25*np.sin(2*np.pi*300*x))*(.5+.5*np.sin(2*np.pi*4*x-np.pi/2))*np.minimum(x/.3,1)*.6
place(b,hum,0); place(b,thump(48,1.0,1.1),1.05); place(b,bell(C6,1.2,.5,.55),1.05); place(b,bell(G5,1.2,.5,.35),1.05,-.3)
save('10-puls-punkt',reverb(b,.3))
print('ok')
