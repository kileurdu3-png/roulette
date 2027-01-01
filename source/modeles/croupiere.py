# La croupière : mêmes outils que le croupier, autres formes. Chargé par croupier.py :
#   blender -b --factory-startup -P modeles/croupier.py -- elle     -> ../modeles/croupiere.bin
TETE,HS=V(0,4.93,.08),.96
A0=V(.98,3.06,-.02);B0=A0+1.75*D1;C0=B0+1.75*D2
OEIL=V(.285,.06,.655);RO=.197;KM=.9;RS=.212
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
    k=q.copy();xb=np.clip(q[...,0]/.25,-1.3,1.3);k[...,1]-=.03*xb*np.abs(xb)+.062*xb**2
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
    d=u(d,ell(Q,(.33,2.45,.3),(.4,.41,.36)),.24);d=u(d,ell(Q,(0,2.47,.3),(.3,.3,.25)),.22)        # buste, tissu tendu entre les deux
    d=u(d,ell(Q,(.58,2.3,-.12),(.28,.7,.34)),.3)
    d=u(d,cap(Q,(.17,3.72,-.12),(.8,3.3,-.1),.17,.2),.28)
    d=u(d,ell(Q,(0,1.5,-.03),(.58,.72,.42)),.32);d=u(d,ell(Q,(0,.02,-.06),(1.08,.98,.74)),.5)     # taille, hanches
    return moins(d,cap(Q,(0,3.1,-.62),(0,1.3,-.55),.05),.22)
plis0=plis
def plis(P,Q,t,mb):return plis0(P,Q,t,mb)*(.22+.4*mb)
def chemise(P,lisse=False):
    Q=miroir(P);b,t=bras(Q);c=torse(Q);mb=st(c-b,-.12,.2);d=u(c,b,.18)
    if not lisse:d=d-plis(P,Q,t,mb)
    d=np.maximum(d,(Q-C0)@D2+.1);d=np.maximum(d,-.9-P[...,1])
    return moins(d,cap(P,(0,3.95,.0),(0,4.6,.02),.28,.36),.05)
def encol(P):return 2.02+2.1*np.abs(P[...,0])                                                     # bord de l'échancrure du gilet
def gilet(P):
    Q=miroir(P);b,t=bras(Q);y,z=P[...,1],P[...,2];v=(y-encol(P))*.43;dev=st(z,-.05,.1)
    d=torse(Q)-.062-.03*np.exp(-((v+.055)/.05)**4)*dev                                            # col châle
    d=d+.016*np.exp(-((P[...,0]-.07)/.014)**2)*(y<2.05)*dev                                       # fermeture
    d=d+.012*np.exp(-((Q[...,0]-.46-.1*np.cos(y*1.6))/.016)**2)*(y<2.3)                           # coutures de la taille
    d=np.maximum(d,np.minimum(v,z+.08));d=np.maximum(d,y-3.62);d=np.maximum(d,.05-b)
    return np.maximum(d,-.85-y)
def manchette(Q):
    a,b=C0-.3*D2,C0-.02*D2;d=cap(Q,a,b,.195,.207);w=(Q-C0)@D2
    d=np.maximum(np.maximum(d,w-.0),-w-.3);return moins(d,cap(Q,C0-.1*D2,C0+.4*D2,.16,.17),.02)
col0=col
def col(P):return col0((P-V(0,3.7,-.03))/V(.72,.5,.6)+V(0,3.84,-.02))*.5          # col bas : sous le menton, sinon il fait barbe
noeud0=noeud
def noeud(P):return noeud0((P-V(0,3.47,.53))/.74+V(0,3.55,.93))*.74
def main(Q):return main_loc((Q-C0-.02*D2)@HM.T/KM)*KM
SOURCIL=([(.1,.3,.845),(.24,.375,.83),(.4,.385,.745),(.54,.3,.61)],[.028,.036,.028,.01])

# --- cheveux longs, raie sur le côté, grandes ondulations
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
def meches():
    L=[];c=V(0,.27,-.1);deg=np.radians
    for couche,(n,gr,fin) in enumerate([(30,.1,0),(26,.05,.28)]):
        for i in range(n):
            a=40+280*(i+.5*couche)/(n-1+couche);av=np.cos(deg(a));sg=1 if a<180 else -1;b=a if a<180 else 360-a
            bas=66+.3*(b-40) if b<100 else 138+(b-100)*.52                                        # devant ou derrière l'épaule, jamais dessus
            pts=[V(.1+.05*sg,1.0,-.08+.5*av)];rs=[.05]
            for ph,g in((38,.05),(64,gr),(92,gr)):
                h=deg(max(b,min(66,40+(ph-38)*.75))+(bas-b)*max(0,(ph-64)/90.))*sg;R=V(.735,.735,.84)+g;pts.append(c+R*V(np.sin(deg(ph))*np.sin(h),np.cos(deg(ph)),np.sin(deg(ph))*np.cos(h)));rs.append(.1)
            lo=(-1.78 if b<100 else -2.15)+fin;k=(i//3)*1.15+couche;h=deg(bas)
            for j,y in enumerate(np.linspace(-.28,lo,7)):
                w=.085*min(1,(j+1)/3);x=np.sin(h)*(.84+.1*st(-y,.7,1.5))+gr-.05;z=np.cos(h)*(.84+.3*st(-y,.8,1.6))-.12
                o=np.sin(y*3.7+k);pts.append(V((x+w*o*np.sin(h))*sg,y,z+w*o*np.cos(h)+.05*np.cos(y*3.7+k)));rs.append([.115,.12,.12,.115,.1,.075,.02][j])
            pts=pts[:4]+[libre(p,.07) for p in pts[4:]];L.append(souple(pts,rs,15))
    for j in range(5):                                                                            # grande mèche qui balaie le front
        e=j*.085;L.append(souple([V(.14,1.0+.02*j,.5-e),V(-.1,1.03,.68-e),V(-.4,.86+.06*j,.7-.8*e),V(-.66,.52+.06*j,.52-e*.7),V(-.79,.1,.36-e*.5),V(-.82,-.3,.28-e*.4)],[.05,.09,.1,.1,.09,.03],11))
    for j in range(4):
        e=j*.09;L.append(souple([V(.16,1.0,.46-e),V(.42,.93+.03*j,.58-e),V(.66,.6+.05*j,.5-e),V(.79,.15,.36-e*.6),V(.82,-.3,.28-e*.5)],[.05,.085,.1,.095,.03],9))
    return L
def calotte(q):
    h=q[...,1]-np.where(q[...,2]>.2,-.1+.72*st(q[...,2],.2,.58),-.45);return np.maximum(ell(q,(0,.27,-.1),(.735,.735,.84))-.07,-h)
BORNES_CHEVEUX=((-1.35,2.55,-1.45),(1.35,6.15,1.45))

# --- peinture
def peau_visage(P,N,q,m,ao):
    c=np.tile(hexa('e3ad88'),(len(P),1));c=mel(c,hexa('f0c4a0'),st(q[:,1],.15,.6)*.5)
    g=lambda p,r:np.exp(-(((m-V(*p))/V(*r))**2).sum(1))
    c=mel(c,hexa('d9705f'),.62*g((.42,-.17,.68),(.17,.13,.3))+.35*g((0,-.16,.92),(.1,.08,.12)))
    c=mel(c,hexa('7b4257'),.62*g((.29,.19,.76),(.2,.075,.2)));c=mel(c,hexa('a4684f'),.18*g((.28,-.1,.78),(.16,.05,.2)))
    xb=np.clip(q[:,0]/.25,-1.3,1.3);yl=q[:,1]-(.03*xb*np.abs(xb)+.062*xb**2)
    lv=np.exp(-((yl+.497)/.082)**6)*np.exp(-((q[:,0])/.205)**8)*(q[:,2]>.7);c=mel(c,hexa('b01828'),.94*lv);c=mel(c,hexa('f08a86'),.35*lv*np.exp(-((yl+.56)/.022)**2)*np.exp(-(q[:,0]/.09)**2))
    c=mel(c,hexa('4d0d14'),.95*np.exp(-((yl+.487)/.012)**2)*(np.abs(q[:,0])<.225)*(q[:,2]>.7))
    c=c*touche(P,6,.035)[:,None];c=mel(hexa('84402f')*c/hexa('e3ad88'),c,ao**.75);return mel(c,hexa('ffe2c2'),.22*st(N[:,1],.2,.9)*ao)
