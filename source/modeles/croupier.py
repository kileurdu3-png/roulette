# Le croupier, sculpté dans Blender. Lancer depuis source/ :
#   blender -b --factory-startup -P modeles/croupier.py            -> ../modeles/croupier.glb
#   ... -- elle                                                    la croupière (formes dans croupiere.py)
#   ... -- tv   (ou -- elle tv)                                    version légère pour la télé
#   ... -- gris                                                    -> photos/croupier-gris.png, le corps seul
# Repère du jeu : x à droite de l'écran, y vers le haut, z vers le joueur. Origine : taille du croupier.
import bpy, sys, os, time
import numpy as np
import openvdb as vdb
from mathutils import Matrix, Vector
T0=time.time(); ARG=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
F=np.float32
V=lambda *a:np.array(a,F)
rng=np.random.default_rng(5)
TETE,HS=V(0,4.98,.12),1.04                       # centre et taille de la tête
A0=V(1.3,3.12,0); D1=V(np.cos(.66),-np.sin(.66),0)
D2=D1+V(0,0,.2); D2/=np.linalg.norm(D2)
B0=A0+1.75*D1; C0=B0+1.75*D2                      # épaule, coude, poignet au repos

# ---------------------------------------------------------------- formes
def lg(a):return np.sqrt((a*a).sum(-1))
def ell(P,c,r):
    q=P-V(*c);r=V(*r);a=lg(q/r);b=lg(q/(r*r))+1e-6;return a*(a-1)/b
def cap(P,a,b,ra,rb=None):
    a,b=V(*a),V(*b);rb=ra if rb is None else rb;ba=b-a;t=np.clip(((P-a)@ba)/(ba@ba),0,1);return lg(P-a-t[...,None]*ba)-(ra+(rb-ra)*t)
def boite(P,c,h,r):
    q=np.abs(P-V(*c))-V(*h)+r;return lg(np.maximum(q,0))+np.minimum(q.max(-1),0)-r
def u(a,b,k=0):
    if k<=0:return np.minimum(a,b)
    h=np.maximum(k-np.abs(a-b),0)/k;return np.minimum(a,b)-h*h*k*.25
def moins(a,b,k=0):return -u(-a,b,k)
def inter(a,b,k=0):return -u(-a,-b,k)
def chaine(P,pts,rs,k=0):
    d=None
    for i in range(len(pts)-1):
        e=cap(P,pts[i],pts[i+1],rs[i],rs[i+1]);d=e if d is None else u(d,e,k)
    return d
def st(x,a,b):
    t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def bruit(P,f=1.,g=0):
    q=P*f;x,y,z=q[...,0]+g*3.1,q[...,1]-g*1.7,q[...,2]+g*2.3
    return (np.sin(x*1.7+1.3*np.sin(y*1.3+z))+np.sin(y*2.1+1.1*np.sin(z*1.7+x*.8))+np.sin(z*1.9+1.4*np.sin(x*1.1-y)))/3
def miroir(P):
    Q=P.copy();Q[...,0]=np.abs(Q[...,0]);return Q

# ---------------------------------------------------------------- tête (repère de la tête, crâne de rayon 1)
OEIL=V(.295,.07,.665);RO=.185
def lentille(x,y,w,h,b=None):
    b=h if b is None else b;R1=(w*w+h*h)/(2*h);R2=(w*w+b*b)/(2*b)
    return np.maximum(np.hypot(x,y+(R1-h))-R1,np.hypot(x,y-(R2-b))-R2)
def visage(q):
    m=miroir(q)
    d=ell(q,(0,.27,-.1),(.735,.735,.84))
    d=u(d,ell(q,(0,-.12,.2),(.58,.7,.6)),.25)
    d=u(d,ell(q,(0,-.52,.3),(.46,.36,.44)),.28)
    d=u(d,ell(m,(.44,-.43,.12),(.18,.27,.26)),.32)                       # angle de la mâchoire
    d=u(d,ell(q,(0,-.84,.56),(.21,.15,.16)),.2)                         # menton
    d=u(d,ell(m,(.4,-.13,.56),(.21,.16,.19)),.3)                      # pommettes
    d=u(d,chaine(m,[(.03,.235,.79),(.25,.3,.77),(.5,.22,.6)],[.075,.085,.06]),.14)   # arcade
    d=moins(d,ell(m,OEIL+V(.0,.0,.13),(.195,.105,.13)),.14)
    # paupières fixes, ouvertes en amande
    p=m-OEIL;e=lg(p*V(1,1.06,1))-(RO+.032);e=moins(e,np.maximum(lentille(p[...,0],p[...,1]-.12*p[...,0]+.005,.165,.088,.075),-p[...,2]),.02)
    d=u(d,e,.075);d=moins(d,lg(p)-(RO+.009))
    # nez
    d=u(d,chaine(q,[(0,.2,.77),(0,.02,.87),(0,-.15,.975)],[.062,.075,.1]),.09)
    d=u(d,ell(q,(0,-.165,.985),(.112,.098,.1)),.05);d=u(d,ell(m,(.105,-.195,.9),(.07,.062,.085)),.05)
    d=moins(d,ell(m,(.052,-.262,.94),(.032,.03,.05)),.03)
    # bouche : museau, lèvres, coin droit relevé (sourire en coin)
    d=u(d,ell(q,(0,-.45,.63),(.3,.2,.24)),.16)
    k=q.copy();xb=np.clip(q[...,0]/.25,-1.3,1.3);k[...,1]-=.03*xb*np.abs(xb)+.062*xb**2
    d=u(d,chaine(k,[(-.2,-.468,.775),(-.07,-.43,.868),(0,-.443,.876),(.07,-.43,.868),(.2,-.468,.775)],[.022,.038,.032,.038,.022]),.03)
    d=u(d,chaine(k,[(-.17,-.512,.785),(0,-.545,.872),(.17,-.512,.785)],[.024,.052,.024]),.03)
    d=moins(d,chaine(k,[(-.245,-.478,.77),(-.09,-.484,.89),(0,-.49,.9),(.09,-.484,.89),(.245,-.478,.77)],[.02,.011,.011,.011,.022]),.022)
    d=moins(d,chaine(m,[(.15,-.17,.875),(.26,-.31,.815),(.34,-.44,.7)],[.008,.01,.006]),.08)   # sillon du sourire
    d=moins(d,ell(q,(0,-.665,.86),(.16,.05,.06)),.1)
    # oreilles
    r=m-V(.745,0,-.06);c,s=np.cos(.42),np.sin(.42);o=np.stack([r[...,0]*c-r[...,2]*s,r[...,1],r[...,0]*s+r[...,2]*c],-1)
    a=ell(o,(.03,.02,0),(.06,.215,.135));a=moins(a,ell(o,(.09,.05,.01),(.05,.135,.075)),.03);a=u(a,ell(o,(.055,-.02,.075),(.03,.05,.03)),.03);a=u(a,ell(o,(.02,-.16,.03),(.045,.07,.065)),.04)
    return u(d,a,.05)
def cou(q):
    d=cap(q,(0,-.45,-.16),(0,-1.75,-.13),.4,.45);m=miroir(q)
    d=u(d,cap(m,(.36,-.5,-.12),(.1,-1.4,.24),.1,.09),.16);return u(d,ell(q,(0,-1.0,.26),(.075,.1,.09)),.12)
def tete(P):
    q=(P-TETE)/HS;return u(visage(q),cou(q),.16)*HS

# ---------------------------------------------------------------- corps et chemise
def bras(Q,g=0):
    """manche : t va de 0 (épaule) à 2 (poignet)"""
    a,b=A0,B0;t1=np.clip(((Q-a)@D1)/1.75,-.2,1);t2=np.clip(((Q-b)@D2)/1.75,0,1);t=np.where(t2>0,1+t2,t1)
    d=cap(Q,A0,B0,.42,.335);d=u(d,ell(Q,A0+.42*D1+V(.03,.1,0),(.5,.4,.42)),.2)              # deltoïde
    d=u(d,ell(Q,A0+1.0*D1+V(0,.03,.09),(.45,.33,.31)),.18);d=u(d,ell(Q,A0+.95*D1+V(0,-.05,-.12),(.5,.33,.3)),.18)
    d=u(d,cap(Q,B0,B0+.55*D2,.335,.345),.12);d=u(d,cap(Q,B0+.5*D2,C0-.12*D2,.345,.265),.15)
    return d,t
def ond(x):return np.sqrt(x*x+.035)-.19                       # creux arrondi, pas une fente
def plis(P,Q,t,mb):
    ang=np.arctan2(Q[...,2],Q[...,1]-(A0[1]-(Q[...,0]-A0[0])*np.tan(.66)));n=bruit(P,1.6)
    n2=bruit(P,2.6,1);dev=.5+.5*np.tanh(2.2*bruit(P,1.1,2)+.4)
    a=ond(np.sin(np.pi*(t*3.3+.75*np.sin(ang+.6)+.55*n+.2*n2)))*(.085*np.exp(-((t-1.02)/.22)**2)*(.35+.65*st(Q[...,2]-A0[2],-.2,.25))+.05*np.exp(-((t-1.74)/.17)**2)+.022*dev)
    b=ond(np.sin(np.pi*(t*2.3-.8*np.sin(ang-.4)+.5*n)))*.05*np.exp(-((t-.33)/.27)**2)
    x,y,z=np.abs(P[...,0]),P[...,1],P[...,2]
    w=y*.75+x*1.35+.25*n;c=ond(np.sin(np.pi*w*1.25))*.075*st(x,.2,.95)*np.exp(-((y-2.45)/.75)**2)
    w=y*1.35-P[...,0]*.8*np.sign(z)+.5*n+.2*n2;e=ond(np.sin(np.pi*w))*.06*np.exp(-((y-.95)/.8)**2)*(.3+.7*dev)
    return (a+b)*mb+(c+e)*(1-mb)
def torse(Q):
    d=ell(Q,(0,2.3,-.02),(1.2,1.45,.76));d=u(d,cap(Q,(0,3.1,-.03),(1.12,3.12,-.03),.44,.4),.4)
    d=u(d,ell(Q,(.5,2.62,.4),(.58,.44,.36)),.28)                                              # pectoraux
    d=u(d,ell(Q,(.95,2.2,-.1),(.36,.9,.45)),.3);d=u(d,ell(Q,(.52,2.75,-.5),(.42,.5,.24)),.25) # dorsaux, omoplates
    d=u(d,cap(Q,(.22,3.92,-.16),(1.0,3.42,-.12),.23,.24),.3)                                  # trapèzes
    d=u(d,ell(Q,(0,.75,.02),(1.0,1.5,.7)),.4);d=u(d,ell(Q,(0,-.5,0),(1.06,.9,.74)),.35)
    return moins(d,cap(Q,(0,3.2,-.86),(0,1.2,-.82),.06),.25)
def chemise(P,lisse=False):
    Q=miroir(P);b,t=bras(Q);c=torse(Q);mb=st(c-b,-.12,.2);d=u(c,b,.22)
    if not lisse:d=d-plis(P,Q,t,mb)
    d=np.maximum(d,(Q-C0)@D2+.12);d=np.maximum(d,-.9-P[...,1])
    return moins(d,cap(P,(0,4.02,.04),(0,4.6,.05),.42,.5),.05)                              # encolure
def manchette(Q):
    a,b=C0-.36*D2,C0-.02*D2;d=cap(Q,a,b,.3,.315);w=(Q-C0)@D2
    d=np.maximum(np.maximum(d,w-.0),-w-.36);return moins(d,cap(Q,C0-.1*D2,C0+.4*D2,.255,.27),.02)
def col(P):
    Q=miroir(P);y=P[...,1]
    r=np.hypot(P[...,0]/1.0,(P[...,2]-.02)/.94)
    bande=np.maximum(np.abs(r-(.5-.05*(y-3.75)))-.035,np.abs(y-3.9)-.24)
    # pointes rabattues : une coque penchée, coupée en triangle
    ex=Q[...,0];z=P[...,2];inc=.62+.62*(4.06-y)
    coque=np.maximum(np.abs(np.hypot(P[...,0],(z-.02)/.94)-inc)-.04,-(z-.0))
    a=(4.13-y)*.95;tri=np.maximum.reduce([y-4.1-.10*ex,(3.52+.28*ex)-y,(.015+.10*(4.1-y))-ex,-z-.35])
    dos=np.maximum(np.abs(np.hypot(P[...,0],(z-.02)/.94)-(.56+.5*(4.1-y)))-.045,np.maximum(np.abs(y-3.83)-.29,z-.08))
    return u(u(bande,np.maximum(coque,tri),.03),dos,.03)
def noeud(P):
    q=miroir(P)-V(0,3.55,.93);x,y,z=q[...,0],q[...,1],q[...,2]
    h=.09+.62*np.clip(x,0,.6)*(1.25-x);pl=.018*np.abs(np.sin(np.arctan2(y,x+.05)*9))*st(x,.02,.2)
    d=ell(np.stack([x,y/np.maximum(h/.22,.2),z+.16*x*x],-1),(.3,0,0),(.33,.22,.11))*.75-pl
    return u(d,boite(q,(0,0,.03),(.085,.1,.085),.05),.025)

# ---------------------------------------------------------------- main (repère : x vers le pouce, y vers les doigts, z vers le dos)
def main_loc(h):
    d=boite(h,(0,.27,0),(.2,.2,.082),.075);d=u(d,cap(h,(0,-.25,0),(0,.12,0),.165,.15),.12)
    d=u(d,ell(h,(.13,.17,-.055),(.1,.17,.085)),.06);d=u(d,ell(h,(-.13,.2,-.05),(.075,.17,.07)),.06)
    doigts=None
    for i,(x,y,L,r,e) in enumerate([(.148,.45,.36,.062,.13),(.05,.475,.41,.065,.03),(-.05,.46,.38,.062,-.06),(-.143,.42,.3,.054,-.17)]):
        p=V(x,y-.06,.0);pts=[p];an=.1;seg=[.42,.31,.27]
        for j,w in enumerate(seg):
            dv=V(np.sin(e)*np.cos(an),np.cos(e)*np.cos(an),-np.sin(an));p=p+dv*(L*w+(.06 if j==0 else 0));pts.append(p);an+=[.26,.3,.2][j]+.05*i
        f=chaine(h,pts,[r,r*.97,r*.9,r*.8],.02);f=u(f,lg(h-pts[1])-r*1.08,.03);f=u(f,lg(h-pts[0]-V(0,.05,.022))-r*1.0,.05)
        doigts=f if doigts is None else u(doigts,f,.008)
    d=u(d,doigts,.045)
    return u(d,chaine(h,[(.12,.1,-.03),(.245,.27,-.075),(.3,.42,-.1),(.315,.52,-.105)],[.085,.075,.066,.052],.02),.06)
HY=D2;HP=V(0,-1,0)-(V(0,-1,0)@HY)*HY;HP/=np.linalg.norm(HP)     # paume vers le bas au repos
HX=np.cross(HY,-HP);HM=np.stack([HX if HX[2]>0 else -HX,HY,-HP],0) # pouce vers l'avant
def main(Q):return main_loc((Q-C0-.02*D2)@HM.T/1.12)*1.12

# ---------------------------------------------------------------- cheveux, barbe, sourcils (repère de la tête)
def ligne(z,x):return np.where(z>.25,.2+.36*st(z,.25,.62),np.where(z<-.1,.2-.62*st(-z,.1,.5),.2))
def meches():
    L=[];N=210
    for i in range(N):
        a=i*2.39996;y=1-(i+.5)/N*.78;r=np.sqrt(max(0,1-y*y));n=V(np.cos(a)*r,y,np.sin(a)*r)
        if n[1]<.42+.1*abs(n[0]) or (n[2]>.3 and n[1]<.5):continue
        base=V(n[0]*.735,.27+n[1]*.735,-.1+n[2]*.84)
        dv=V(.22+.35*(rng.random()-.5)+.35*n[0],0,1.0+.4*(rng.random()-.5));dv-=n*(dv@n);dv/=np.linalg.norm(dv)
        l=.30+.12*rng.random();s=np.cross(n,dv)*(rng.random()-.5)*.5
        p1=base+n*.075+dv*l*.35+s*l*.4;p2=base+n*(.105+.05*rng.random())+dv*l*.75+s*l*.2;p3=base+n*.055+dv*l*1.12-s*l*.5
        if n[2]>.35:                                      # la frange s'arrête au-dessus des sourcils
            for p in(p1,p2,p3):p[1]=max(p[1],.60-.25*abs(p[0]))
        L.append(([base-n*.03,p1,p2,p3],[.085,.088,.066,.018]))
    return L

# ---------------------------------------------------------------- maillage
def maille(f,lo,hi,h,cible,nom,par_bloc=None,doux=0):
    cible=int(cible*(.34 if 'tv' in ARG and nom!='col' else 1))             # télé : trois fois moins de facettes
    lo,hi=V(*lo),V(*hi);n=np.ceil((hi-lo)/h).astype(int)+1
    ax=[lo[i]+h*np.arange(n[i],dtype=F) for i in range(3)];D=np.empty(n,F)
    if par_bloc: D=par_bloc(ax,n)
    else:
        for i0 in range(0,n[0],24):
            X=np.stack(np.meshgrid(ax[0][i0:i0+24],ax[1],ax[2],indexing='ij'),-1);D[i0:i0+24]=f(X)
    g=vdb.FloatGrid(1.0);g.copyFromArray(np.clip(D,-4*h,4*h).astype(np.float64));P,Tr,Qd=g.convertToPolygons(0.0,0.0)
    P=np.asarray(P)*h+lo;me=bpy.data.meshes.new(nom);me.from_pydata([(p[0],-p[2],p[1]) for p in P.tolist()],[],[tuple(int(k) for k in reversed(t)) for t in np.concatenate([np.asarray(Qd)]).tolist()]+[tuple(int(k) for k in reversed(t)) for t in np.asarray(Tr).tolist()])
    me.update();o=bpy.data.objects.new(nom,me);bpy.context.collection.objects.link(o);bpy.context.view_layer.objects.active=o
    tri=sum(len(p.vertices)-2 for p in me.polygons)
    if doux:l=o.modifiers.new('l','SMOOTH');l.factor=.5;l.iterations=doux
    if tri>cible:
        m=o.modifiers.new('d','DECIMATE');m.ratio=cible/tri;m.use_collapse_triangulate=True;dg=bpy.context.evaluated_depsgraph_get();neuf=bpy.data.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=neuf
    # sens des faces : vers l'extérieur
    P=sommets(o);N=normales(o);k=np.arange(0,len(P),max(1,len(P)//400))
    if f is not None and np.mean(f(P[k]+N[k]*h)-f(P[k]-N[k]*h))<0:o.data.flip_normals()
    o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));print(f'{nom:12s} {len(P):6d} sommets {len(o.data.polygons):6d} faces  {time.time()-T0:5.1f} s');return o
def sommets(o):
    a=np.empty(len(o.data.vertices)*3,F);o.data.vertices.foreach_get('co',a);a=a.reshape(-1,3);return np.stack([a[:,0],a[:,2],-a[:,1]],-1)
def normales(o):
    a=np.empty(len(o.data.vertices)*3,F);o.data.vertex_normals.foreach_get('vector',a);a=a.reshape(-1,3);return np.stack([a[:,0],a[:,2],-a[:,1]],-1)
def blocs_meches(L,cal):
    def g(ax,n):
        X=np.stack(np.meshgrid(*ax,indexing='ij'),-1);D=cal((X-TETE)/HS)
        for pts,rs in L:
            q=np.array(pts)*HS+TETE;lo=q.min(0)-.16;hi=q.max(0)+.16;s=tuple(slice(max(0,int(np.searchsorted(ax[i],lo[i]))),int(np.searchsorted(ax[i],hi[i]))) for i in range(3))
            D[s]=u(D[s],chaine((X[s]-TETE)/HS,pts,rs),.022)
        return D*HS
    return g
def toutes(L,cal):
    def f(P):
        q=(P-TETE)/HS;d=cal(q)
        for pts,rs in L:d=u(d,chaine(q,pts,rs),.022)
        return d*HS
    return f

KM,RS=1.12,.318                                    # taille des mains, rayon des strass
SOURCIL=([(.1,.305,.86),(.25,.365,.845),(.41,.36,.755),(.545,.275,.62)],[.05,.056,.045,.014])
ICI=os.path.dirname(os.path.abspath(__file__));ELLE='elle' in ARG
if ELLE:calotte_elle=None;exec(open(os.path.join(ICI,'croupiere.py'),encoding='utf-8').read());calotte_elle=calotte
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete()
O={}
O['tete']=maille(tete,(-1.05,3.45,-1.0),(1.05,6.15,1.35),.021,15000,'tete',None,1)
O['chemise']=maille(chemise,*(((-2.3,-.95,-1.05),(2.3,4.1,1.1),.026,13000) if ELLE else((-4.1,-.95,-1.05),(4.1,4.3,1.15),.034,17000)),'chemise',None,2)
O['main']=maille(main,C0-V(.75,1.05,.75),C0+V(1.2,.6,.85),.017,4600,'main')
O['manchette']=maille(manchette,C0-V(.8,.55,.6),C0+V(.45,.75,.6),.02,1300,'manchette')
if not ELLE:O['col']=maille(col,(-1.05,3.4,-.9),(1.05,4.3,1.1),.0155,4400,'col',None,7)
if not ELLE:O['noeud']=maille(noeud,(-.8,3.2,.5),(.8,3.95,1.2),.014,2600,'noeud',None,2)
L=meches()
def calotte(q):
    h=q[...,1]-ligne(q[...,2],q[...,0]);return ell(q,(0,.27,-.1),(.735,.735,.84))-.055*st(h,.12,.5)+.05*(1-st(h,-.1,.2))
if ELLE:calotte=calotte_elle
O['cheveux']=maille(toutes(L,calotte),*(BORNES_CHEVEUX if ELLE else((-1.1,4.9,-1.15),(1.1,6.45,1.3))),.022,19000 if ELLE else 13000,'cheveux',blocs_meches(L,calotte))
def barbe(P):
    q=(P-TETE)/HS;m=miroir(q);v=visage(q)
    s=.007*np.sin(q[...,0]*62+7*np.sin(q[...,1]*7))
    zone=u(ell(q,(0,-.83,.68),(.235,.2,.3)),ell(q,(0,-.98,.68),(.13,.12,.1)),.1)
    bouc=np.maximum(v-.055,zone);bouc=u(bouc,ell(q,(0,-.99,.66),(.15,.14,.13)),.08);bouc=np.maximum(bouc,-(lg((q-V(0,-.5,.85))/V(1.5,1,1))-.135))
    mous=chaine(m,[(.025,-.335,.905),(.13,-.345,.87),(.235,-.385,.795),(.3,-.45,.715),(.315,-.53,.67)],[.036,.04,.035,.028,.02],.02)
    return u(bouc+s,mous,.03)*HS
if ELLE:barbe=lambda P:np.full(P.shape[:-1],9,F)
else:O['barbe']=maille(barbe,(-.5,3.6,.4),(.5,4.75,1.25),.0135,4200,'barbe',None,2)
def sourcil(P):
    q=(P-TETE)/HS;m=miroir(q);s=0
    return (chaine(m,*SOURCIL,.03)+s)*HS
O['sourcils']=maille(sourcil,(-.7,5.1,.6),(.7,5.5,1.15),.0135,1800,'sourcils',None,3)
if ELLE:
    O['gant']=maille(gant,(1.3,.6,-.75),(4.1,2.9,1.0),.022,3600,'gant',None,2)
    O['ourlet']=maille(ourlet,(1.2,1.9,-.6),(2.3,3.1,.6),.017,700,'ourlet')
    O['ceinture']=maille(ceinture,(-1.1,1.0,-.9),(1.1,1.85,.9),.021,1500,'ceinture',None,1)
    O['fleur']=maille(fleur,TETE+FL*HS-.5,TETE+FL*HS+.55,.0125,2600,'fleur')
print('total faces',sum(len(o.data.polygons) for o in O.values()))
exec(open(os.path.join(ICI,'croupier_suite.py'),encoding='utf-8').read())
