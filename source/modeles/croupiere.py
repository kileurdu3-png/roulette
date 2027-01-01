# La diva de casino : mêmes outils que le croupier, autres formes (robe rouge à paillettes, gants noirs, bijoux dorés, grande coiffure). Chargé par croupier.py :
#   blender -b --factory-startup -P modeles/croupier.py -- elle     -> ../modeles/croupiere.bin
TETE,HS=V(0,4.93,.08),.96
A0=V(.98,3.06,-.02);B0=A0+1.75*D1;C0=B0+1.75*D2
OEIL=V(.285,.06,.655);RO=.197;KM=.9;RS=.212
def pli_bouche(x):return .05*x*np.abs(x)+.058*x**2                 # coin gauche relevé : sourire en coin
def visage(q):
    m=miroir(q)
    d=ell(q,(0,.27,-.1),(.72,.73,.82))
    d=u(d,ell(q,(0,-.1,.2),(.55,.66,.58)),.25)
    d=u(d,ell(q,(0,-.48,.32),(.36,.34,.40)),.28)
    d=u(d,ell(m,(.34,-.42,.14),(.14,.21,.22)),.3)
    d=u(d,ell(q,(0,-.79,.55),(.125,.12,.13)),.2)
    d=u(d,ell(m,(.37,-.13,.55),(.2,.15,.19)),.28)
    d=u(d,chaine(m,[(.03,.24,.765),(.25,.31,.75),(.47,.23,.6)],[.055,.06,.045]),.16)
    d=moins(d,ell(m,OEIL+V(0,0,.13),(.195,.115,.13)),.14)
    p=m-OEIL;e=lg(p*V(1,1.04,1))-(RO+.028);e=moins(e,np.maximum(lentille(p[...,0],p[...,1]-.17*p[...,0]+.002,.182,.108,.078),-p[...,2]),.02)
    d=u(d,e,.075);d=moins(d,lg(p)-(RO+.009))
    d=u(d,chaine(q,[(0,.18,.765),(0,.02,.825),(0,-.13,.905)],[.045,.05,.06]),.09)
    d=u(d,ell(q,(0,-.145,.925),(.075,.068,.075)),.05);d=u(d,ell(m,(.072,-.175,.868),(.045,.042,.06)),.05)
    d=moins(d,ell(m,(.038,-.222,.89),(.022,.02,.035)),.025)
    d=u(d,ell(q,(0,-.44,.62),(.28,.19,.24)),.16)
    k=q.copy();xb=np.clip(q[...,0]/.25,-1.3,1.3);k[...,1]-=pli_bouche(xb)
    d=u(d,chaine(k,[(-.19,-.462,.765),(-.07,-.418,.862),(0,-.432,.868),(.07,-.418,.862),(.19,-.462,.765)],[.02,.046,.038,.046,.02]),.03)
    d=u(d,chaine(k,[(-.165,-.515,.78),(0,-.556,.872),(.165,-.515,.78)],[.024,.066,.024]),.03)
    d=moins(d,chaine(k,[(-.235,-.474,.765),(-.09,-.482,.892),(0,-.49,.902),(.09,-.482,.892),(.235,-.474,.765)],[.016,.01,.01,.01,.018]),.022)
    d=moins(d,ell(q,(0,-.675,.85),(.13,.04,.05)),.1)
    r=m-V(.72,0,-.06);c,s=np.cos(.35),np.sin(.35);o=np.stack([r[...,0]*c-r[...,2]*s,r[...,1],r[...,0]*s+r[...,2]*c],-1)
    return u(d,ell(o,(.02,.02,0),(.05,.18,.12)),.05)
def cou(q):return cap(q,(0,-.45,-.16),(0,-1.75,-.12),.275,.315)
def bras(Q,g=0):
    a,b=A0,B0;t1=np.clip(((Q-a)@D1)/1.75,-.2,1);t2=np.clip(((Q-b)@D2)/1.75,0,1);t=np.where(t2>0,1+t2,t1)
    d=cap(Q,A0,B0,.285,.215);d=u(d,ell(Q,A0+.3*D1+V(.02,.06,0),(.37,.29,.3)),.2)
    d=u(d,cap(Q,B0,B0+.55*D2,.215,.222),.12);d=u(d,cap(Q,B0+.5*D2,C0-.12*D2,.222,.172),.15)
    return d,t
def torse(Q):
    d=ell(Q,(0,2.62,-.05),(.8,.92,.5));d=u(d,cap(Q,(0,3.08,-.05),(.9,3.07,-.05),.33,.28),.35)
    d=u(d,ell(Q,(.3,2.46,.28),(.43,.42,.31)),.32);d=u(d,ell(Q,(0,2.46,.3),(.42,.38,.33)),.3)        # buste d'un seul tenant, tissu tendu
    d=u(d,ell(Q,(.58,2.3,-.12),(.28,.7,.34)),.3)
    d=u(d,cap(Q,(.17,3.72,-.12),(.8,3.3,-.1),.17,.2),.28)
    d=u(d,ell(Q,(0,1.5,-.03),(.58,.72,.42)),.32);d=u(d,ell(Q,(0,.02,-.06),(1.08,.98,.74)),.5)     # taille, hanches
    return moins(d,cap(Q,(0,3.1,-.62),(0,1.3,-.55),.05),.22)
plis0=plis
def plis(P,Q,t,mb):return plis0(P,Q,t,mb)*(.16+.3*mb)
AXE=.92                                                                                            # fin de la manche, le long du bras
def manche(Q,b):
    """épaule bouffante, puis manche serrée au-dessus du coude"""
    r=Q-A0;w=r@D1;ang=np.arctan2(Q[...,2]-A0[2],r[...,1]*D1[0]-r[...,0]*D1[1])
    e=ell(Q,A0+.3*D1+V(.03,.2,0),(.5,.44,.46))+.026*np.abs(np.sin(ang*5+.6*bruit(Q,1.4)))*st(w,-.2,.25)
    return np.maximum(u(b-.03,e,.12),w-AXE)
def chemise(P,lisse=False):
    """la robe, sans ses paillettes"""
    Q=miroir(P);b,t=bras(Q);c=torse(Q);mb=st(c-b,-.12,.2);d=u(c,manche(Q,b),.16)
    if not lisse:d=d-plis(P,Q,t,mb)
    d=np.maximum(d,-.9-P[...,1]);return moins(d,cap(P,(0,3.95,.0),(0,4.6,.02),.28,.36),.05)
def gant(Q):
    """long gant noir, de la manche au poignet"""
    b,t=bras(Q);d=b-plis0(Q,Q,t,1)*.22;return np.maximum(np.maximum(d,AXE-.14-(Q-A0)@D1),(Q-C0)@D2+.1)
def ourlet(Q):
    w=(Q-A0)@D1;b,t=bras(Q);return np.maximum(np.abs(b-.045)-.03,np.abs(w-AXE)-.06)
def ceinture(P):
    Q=miroir(P);y=P[...,1]-1.5+.16*np.exp(-(P[...,0]/.3)**2)*(P[...,2]>0);return np.maximum(torse(Q)-.05,np.abs(y)-.1-.05*np.exp(-(P[...,0]/.16)**2)*(P[...,2]>0))
def manchette(Q):
    """large bracelet doré, par-dessus le gant"""
    a,b=C0-.42*D2,C0-.06*D2;d=cap(Q,a,b,.222,.215);w=(Q-C0)@D2
    return moins(np.maximum(np.maximum(d,w+.06),-w-.42)+.014*np.exp(-((np.abs(w+.24)-.1)/.02)**2),cap(Q,C0-.6*D2,C0+.4*D2,.17,.17),.02)
def main(Q):return main_loc((Q-C0-.02*D2)@HM.T/KM)*KM
SOURCIL=([(.1,.35,.845),(.24,.415,.83),(.4,.425,.745),(.545,.315,.61)],[.026,.036,.027,.01])

# --- grande coiffure : volume sur le dessus, mèches ramenées derrière les oreilles, cascade de boucles dans le dos
def libre(q,r):
    """écarte une mèche du corps"""
    p=(q*HS+TETE).astype(F)
    for _ in range(12):
        f=lambda a:np.minimum(chemise(a[None],True)[0]-.07,cou((a[None]-TETE)/HS)[0]*HS);d=f(p)
        if d>=r:break
        g=np.array([f(p+e)-f(p-e) for e in np.eye(3,dtype=F)*.03]);p=p+g/max(1e-5,np.linalg.norm(g))*(r-d)*.9
    return (p-TETE)/HS
def souple(pts,rs,n):
    p=np.array([pts[0]]+list(pts)+[pts[-1]],F);r=np.array(rs,F);P=[];R=[]
    for t in np.linspace(0,len(pts)-1-1e-4,n):
        i=int(t);f=t-i;a,b,c,d=p[i:i+4];P.append(.5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3));R.append(r[i]*(1-f)+r[i+1]*f)
    return P,R
CC,CR_=V(0,.42,-.2),V(.84,.86,.9)                                                                  # le volume, plus haut et plus large que le crâne
def meches():
    L=[];deg=np.radians
    for couche,(n,gr,fin) in enumerate([(34,.08,0),(28,.0,.3),(20,.17,.55)]):
        for i in range(n):
            a=62+236*(i+.5*(couche%2))/(n-1+couche%2);sg=1 if a<180 else -1;b=a if a<180 else 360-a
            bas=122+(b-62)*.49                                                                     # tout passe derrière l'oreille
            pts=[V(.1+.06*sg,1.27,.1+.45*np.cos(deg(a)))];rs=[.06]
            for ph in(40,66,92):
                h=deg(b+(bas-b)*st(np.array(ph*1.),40,88)+7*np.sin(ph*.075+(i//2)*1.35))*sg;R=CR_+gr+.045*np.sin(ph*.09+(i//2)*2.1);pts.append(CC+R*V(np.sin(deg(ph))*np.sin(h),np.cos(deg(ph)),np.sin(deg(ph))*np.cos(h)));rs.append(.115)
            k=(i//2)*1.35+couche*1.9;h=deg(bas)
            for j,y in enumerate(np.linspace(-.05,-1.72+fin,8)):
                w=.13*min(1,(j+1)/3);l=.98+.17*np.sin(min(1,j/5)*np.pi)+gr;o=np.sin(y*5.2+k);o2=np.cos(y*5.2+k)
                pts.append(V((np.sin(h)*l+w*o)*sg,y,np.cos(h)*l*.86-.2-w*abs(o2)));rs.append([.125,.135,.14,.14,.135,.12,.095,.03][j])
            pts=pts[:5]+[libre(p,.08) for p in pts[5:]];L.append(souple(pts,rs,19))
    for couche,(n,g) in enumerate([(24,0),(21,.05),(17,.1)]):                                             # le devant : raie à gauche, grande vague qui monte du front et retombe sur les côtés, par paquets
        for i in range(n):
            a=-84+168*(i+.5*couche)/(n-1+couche);s_,c=np.sin(deg(a)),np.cos(deg(a));y0=.66-.4*(a/84)**2;sg=1 if a>32 else -1;q=(i+couche)//3;v=.06*np.sin(q*2.4+couche);r_=(.08+.045*rng.random() if couche<2 else .05)
            lg_=(.34 if sg>0 else .5)*c*(.12+.88*st(np.abs(a-32.),0,34));o=.07*np.sin(q*1.7)
            L.append(souple([V(.69*s_,y0-.02,.62*c-.03),V(.8*s_+.1*sg*c,y0+.15,.78*c+g+o*.5),V(.86*s_+lg_*.62*sg,y0+.47-.1*s_*s_+g+v,.72*c+g+o),V(.84*s_+lg_*1.1*sg,1.36-.34*s_*s_-.16*lg_+g+v,.3*c),V(np.clip(.8*s_+lg_*1.5*sg,-.93,.93),1.02-.25*s_*s_+g-v,-.22),V(sg*(.9-.25*c),.56,-.6),V(sg*.62,.2,-.9)],[.045,r_,r_+.02,r_+.03,r_+.02,r_,.05],17))
    return L
def front(q):
    """hauteur de la naissance des cheveux, tout autour de la tête"""
    a=np.abs(np.degrees(np.arctan2(q[...,0],q[...,2]+.12)));return np.where(a<84,.66-.4*(a/84)**2,.26-.95*st(a,88.,112.))
def calotte(q):
    return np.maximum(u(ell(q,(0,.27,-.1),(.735,.735,.84))-.022,ell(q,V(0,.5,-.32),V(.8,.8,.72)),.1),front(q)-q[...,1])
BORNES_CHEVEUX=((-1.5,2.75,-1.75),(1.5,6.5,1.3))

# --- fleur de velours dans les cheveux, côté gauche
FL=V(.83,.62,.3);FN=V(.8,.25,.55);FN/=np.linalg.norm(FN);FX=np.cross(V(0,1,0),FN);FX/=np.linalg.norm(FX);FY=np.cross(FN,FX)
def fleur(P):
    q=(P-TETE)/HS-FL-FN*.08;x,y,z=q@FX,q@FY,q@FN;d=None
    for n,ray,inc,tp in((6,.19,.1,.0),(5,.115,.42,.5),(3,.05,.9,.2)):
        for i in range(n):
            a=2*np.pi*(i+tp)/n;c,s=np.cos(a),np.sin(a);l=x*c+y*s-ray;m=-x*s+y*c;h=z-.02-inc*.16;ci,si=np.cos(inc),np.sin(inc);l,h=l*ci+h*si,-l*si+h*ci
            e=ell(np.stack([l,m,h-.5*(l*l+m*m)/.2],-1),(0,0,0),(.135,.125,.032));d=e if d is None else np.minimum(d,e)
    return d*HS

# --- peinture
def peau_visage(P,N,q,m,ao):
    c=np.tile(hexa('e3ad88'),(len(P),1));c=mel(c,hexa('f0c4a0'),st(q[:,1],.15,.6)*.5)
    g=lambda p,r:np.exp(-(((m-V(*p))/V(*r))**2).sum(1))
    c=mel(c,hexa('d9705f'),.62*g((.42,-.17,.68),(.17,.13,.3))+.35*g((0,-.16,.92),(.1,.08,.12)))
    c=mel(c,hexa('8a3b2c'),.55*g((.3,.2,.76),(.21,.085,.2)));c=mel(c,hexa('e0a040'),.5*g((.27,.235,.78),(.13,.045,.2)));c=mel(c,hexa('a4684f'),.18*g((.28,-.1,.78),(.16,.05,.2)))
    xb=np.clip(q[:,0]/.25,-1.3,1.3);yl=q[:,1]-pli_bouche(xb)
    lv=np.exp(-((yl+.497)/.082)**6)*np.exp(-((q[:,0])/.205)**8)*(q[:,2]>.7);c=mel(c,hexa('b01828'),.94*lv);c=mel(c,hexa('f08a86'),.35*lv*np.exp(-((yl+.56)/.022)**2)*np.exp(-(q[:,0]/.09)**2))
    c=mel(c,hexa('4d0d14'),.95*np.exp(-((yl+.487)/.012)**2)*np.exp(-(q[:,0]/.2)**8)*(q[:,2]>.7))
    bas=1-st(P[:,1],3.75,4.1);ao=ao*(1-bas)+bas*(.45+.55*lisse(ao.astype(F),O['tete'],25));c=c*(1+(touche(P,6,.035)-1)*(1-bas))[:,None];c=mel(hexa('84402f')*c/hexa('e3ad88'),c,ao**.75);c=mel(c,hexa('2c120c'),.95*(((q-V(.215,-.375,.79))/V(.021,.021,.2))**2).sum(1)[:,None].__lt__(1)[:,0]);return mel(c,hexa('ffe2c2'),.22*st(N[:,1],.2,.9)*ao)
