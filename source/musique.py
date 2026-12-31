# Morceau original composé et calculé ici : aucun extrait, aucun droit à payer
import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
sr=44100;bpm=116;beat=60/bpm;R=np.random.default_rng(12);bars=64;N=int(bars*4*beat*sr);T=N+sr*4
mixb={k:np.zeros((T,2)) for k in('rh','vb','bs','dr')}
f=lambda m:440*2**((m-69)/12)
sw=lambda b:(np.floor(b)+(.64 if abs(b%1-.5)<.01 else b%1))*beat
def put(k,t,s,pan=0,g=1):
    i=int(max(0,t)*sr);s=s[:T-i];mixb[k][i:i+len(s),0]+=s*g*np.cos((pan+1)*np.pi/4);mixb[k][i:i+len(s),1]+=s*g*np.sin((pan+1)*np.pi/4)
def env(n,a,rel):
    e=np.ones(n);A=int(a*sr);e[:A]=np.linspace(0,1,A);r=int(rel*sr);e[-r:]*=np.linspace(1,0,r)**2;return e
def rhodes(m,d,v):
    n=int((d+.25)*sr);t=np.arange(n)/sr;h=f(m);x=np.sin(2*np.pi*h*t+(1.5*v)*np.exp(-t*5)*np.sin(2*np.pi*h*t))+.12*v*np.exp(-t*14)*np.sin(2*np.pi*h*7*t)
    return x*np.exp(-t*1.1)*env(n,.004,.2)*v
def vibes(m,d,v):
    n=int((d+1.1)*sr);t=np.arange(n)/sr;h=f(m);x=np.sin(2*np.pi*h*t)+.22*np.exp(-t*9)*np.sin(2*np.pi*h*4*t)+.05*np.exp(-t*22)*np.sin(2*np.pi*h*10*t)
    return x*np.exp(-t*1.9)*(1+.22*np.sin(2*np.pi*5.2*t))*env(n,.002,.4)*v
def bass(m,d,v):
    n=int(d*sr);t=np.arange(n)/sr;h=f(m);x=sum(np.sin(2*np.pi*h*k*t+.3*k)*a*np.exp(-t*(1.6+k*1.5)) for k,a in((1,1),(2,.55),(3,.28),(4,.14),(5,.07)))
    c=R.normal(size=n)*np.exp(-t*90)*.12;return (x+c)*env(n,.006,.05)*v
def noise(d,lo,hi,dec):
    n=int(d*sr);return sosfilt(butter(2,[lo,hi],'band',fs=sr,output='sos'),R.normal(size=n))*np.exp(-np.arange(n)/sr*dec)
# accords : (basse, voix) par demi-mesure ou mesure
C={'F':(41,(57,60,64,67)),'D7':(38,(54,60,64,71)),'Gm':(43,(58,62,65,69)),'C7':(36,(58,62,64,69)),'Am':(45,(55,60,64,71)),'Db':(38,(54,60,63,69)),'Bb':(46,(57,62,65,72)),'Bbm':(46,(55,61,65,72)),'F7':(41,(57,63,67,74)),'Bo':(47,(56,62,65,71)),'F6':(41,(57,62,65,67))}
A=['F','D7','Gm','C7','Am','Db',('Gm','C7'),'F6'];B=['Bb','Bbm','F','F7','Bb','Bo','Gm','C7'];song=(A+A+B+A)*2
MA=[(0,1,.5,69),(0,1.5,.5,72),(0,2,1.5,76),(1,0,1,74),(1,1.5,.5,72),(1,2,1.5,66),(2,.5,.5,70),(2,1,.5,74),(2,1.5,.5,77),(2,2,1.5,74),(3,0,.5,76),(3,.5,.5,74),(3,1,1,70),(3,2.5,1,67),(4,0,1.5,72),(4,2,.5,76),(4,2.5,.5,74),(4,3,.9,72),(5,0,1,75),(5,1.5,.5,74),(5,2,.5,72),(5,2.5,1,69),(6,0,1,70),(6,1,.5,69),(6,1.5,.5,67),(6,2,1,64),(6,3,.5,67),(7,0,2.5,65)]
MB=[(0,0,2,74),(0,2,1.5,77),(1,0,1.5,73),(1,2,1.5,70),(2,.5,.5,72),(2,1,.5,76),(2,1.5,1,79),(2,3,.5,76),(3,0,2.5,75),(4,0,1,74),(4,1.5,.5,77),(4,2,1.5,81),(5,0,1,80),(5,1.5,.5,77),(5,2,1.5,74),(6,.5,.5,70),(6,1,.5,72),(6,1.5,.5,74),(6,2,1.5,77),(7,0,1,76),(7,1.5,.5,74),(7,2,1.5,70)]
def mel(o,M,v):
    for b,p,d,m in M:put('vb',sw((o+b)*4+p),vibes(m,d*beat,v*(.85+.3*R.random())),.25,.2)
for c in range(2):
    for s,M in enumerate((MA,MA,MB,MA)):
        o=c*32+s*8
        if c==0 or s==3:mel(o,M,1)
        else:                          # chœur improvisé au piano électrique sur les notes des accords
            last=72
            for b in range(8):
                ch=song[o+b];
                for p in(0,.5,1,1.5,2,2.5,3,3.5):
                    if R.random()<(.62 if b%4<3 else .3):
                        k=ch if isinstance(ch,str) else ch[int(p>=2)];pool=[n+12*q for n in C[k][1] for q in(0,1,2) if 64<=n+12*q<=84];w=np.array([np.exp(-abs(n-last)/3.5)*(0.2 if n==last else 1) for n in pool]);last=int(R.choice(pool,p=w/w.sum()))
                        put('rh',sw((o+b)*4+p),rhodes(last,.42*beat if R.random()<.7 else beat,.8),-.1,.17)
for b,ch in enumerate(song):
    parts=[(ch,0,4)] if isinstance(ch,str) else [(ch[0],0,2),(ch[1],2,2)]
    nx=song[(b+1)%64];nx=nx if isinstance(nx,str) else nx[0]
    for k,s0,l in parts:
        root,v=C[k];fifth=root+7 if root+7<=50 else root-5;third=root+(3 if k in('Gm','Am','Bbm','Bo') else 4)
        line=[root,third,fifth,None][:l] if l==4 else [root,None]
        tgt=C[nx][0] if s0+l==4 else C[parts[1][0]][0]
        for q,m in enumerate(line):
            m=m if m is not None else tgt+(1 if R.random()<.5 else -1)
            put('bs',(b*4+s0+q)*beat,bass(m,beat*.96,.9+.1*R.random()),0,.34)
        for p,d in ([(0,.9),(1.5,.4)] if b%2==0 else [(.5,.4),(2.5,1.1)]) if l==4 else [(0,.7)]:
            for j,m in enumerate(v):put('rh',sw(b*4+s0+p)+j*.006,rhodes(m,d*beat,.55),-.3+.1*j,.085)
    for q in range(4):
        put('dr',(b*4+q)*beat,noise(.35,5200,11000,11),.35,.10 if q%2 else .075)
        if q%2:put('dr',sw(b*4+q+.5),noise(.2,5200,11000,16),.35,.06);put('dr',(b*4+q)*beat,noise(.09,3500,9000,55),-.3,.16)
        t=np.arange(int(.18*sr))/sr;put('dr',(b*4+q)*beat,np.sin(2*np.pi*(52*t+14*(1-np.exp(-t*30))/30))*np.exp(-t*22),0,.10)
        n=int(beat*sr);put('dr',(b*4+q)*beat,sosfilt(butter(1,[1800,6000],'band',fs=sr,output='sos'),R.normal(size=n))*np.sin(np.linspace(0,np.pi,n))**2,-.15,.022)
    if b%8==7:
        for q in(2.5,3,3.5):put('dr',sw(b*4+q),noise(.13,900,5200,30),0,.16)
ir=R.normal(size=(int(1.5*sr),2))*np.exp(-np.arange(int(1.5*sr))/sr*4.2)[:,None];ir/=np.sqrt((ir**2).sum(0))
dry=sum(mixb.values());wet=mixb['rh']*.8+mixb['vb']+mixb['dr']*.35+mixb['bs']*.08
out=dry+.22*np.stack([fftconvolve(wet[:,i],ir[:,i])[:T] for i in(0,1)],1)
loop=out[:N].copy();loop[:T-N]+=out[N:]     # la résonance de fin rejoint le début : boucle sans coupure
loop=np.tanh(loop/np.abs(loop).max()*1.5);loop*=.84/np.abs(loop).max()
import scipy.io.wavfile as w;w.write('musique.wav',sr,(loop*32767).astype(np.int16))
for k,v in mixb.items():print(k,'rms',round(float(np.sqrt((v[:N]**2).mean())),4))
