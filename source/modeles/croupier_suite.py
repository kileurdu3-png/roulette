def mirx(o,nom):
    n=o.copy();n.data=o.data.copy();n.name=nom;bpy.context.collection.objects.link(n)
    a=np.empty(len(n.data.vertices)*3,F);n.data.vertices.foreach_get('co',a);a[0::3]*=-1;n.data.vertices.foreach_set('co',a);n.data.flip_normals();n.data.update();return n
for k in('main','manchette'):O[k+'0']=mirx(O[k],k+'0')
# ---------------------------------------------------------------- suite : peinture, articulation, fichier du jeu
def lin(c):c=np.clip(c,0,1);return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def hexa(h):return np.array([int(h[i:i+2],16)/255 for i in(0,2,4)],F)
def mel(a,b,k):k=np.clip(k,0,1)[:,None];return a*(1-k)+b*k
tous_cheveux=toutes(L,calotte)
def scene(P):
    Q=miroir(P);d=np.minimum.reduce([tete(P),chemise(P),col(P),noeud(P),barbe(P),manchette(Q)]+([gilet(P)] if ELLE else []));h=(P[:,1]>2.5)&(np.abs(P[:,0])<1.5) if ELLE else P[:,1]>4.6
    if h.any():d[h]=np.minimum(d[h],tous_cheveux(P[h]))
    m=Q[:,0]>3.2
    if m.any():d[m]=np.minimum(d[m],main(Q[m]))
    return d
def creux(P,N):
    """ombre des creux : 1 = dégagé, 0 = enfoncé"""
    o=0
    for e,w in((.05,.9),(.12,.8),(.26,.6),(.55,.4)):o=o+w*np.clip(e-scene(P+N*e),0,e*1.2)/e
    return np.clip(1-o/1.7,0,1)
def courbe(f,P,e=.05):
    """arêtes (positif) et sillons (négatif)"""
    a=-6*f(P)
    for d in np.eye(3,dtype=F)*e:a=a+f(P+d)+f(P-d)
    return a/(e*e)
def touche(P,f=5,a=.05):
    """coups de pinceau et usure"""
    return 1+a*np.sign(b:=bruit(P*V(1,.55,1),f,3))*np.abs(b)**.7+a*.6*bruit(P,f*2.7,5)
PIECES=[]                                          # (matière, positions, normales, couleurs sRGB, triangles, poids {os: w}, uv)
def tri(o):
    o.data.calc_loop_triangles();a=np.empty(len(o.data.loop_triangles)*3,np.int32);o.data.loop_triangles.foreach_get('vertices',a);return a.reshape(-1,3)
def ajoute(mat,o,coul,poids,uv=None):PIECES.append([mat,sommets(o),normales(o),coul,tri(o),poids,uv])
def lisse(w,o,n=6):
    e=np.empty(len(o.data.edges)*2,np.int32);o.data.edges.foreach_get('vertices',e);e=e.reshape(-1,2);c=np.zeros(len(w),F);np.add.at(c,e[:,0],1);np.add.at(c,e[:,1],1)
    for _ in range(n):
        s=np.zeros_like(w);np.add.at(s,e[:,0],w[e[:,1]]);np.add.at(s,e[:,1],w[e[:,0]]);w=.5*w+.5*s/np.maximum(c,1)
    return w

# --- peau du visage
o=O['tete'];P,N=sommets(o),normales(o);q=(P-TETE)/HS;m=miroir(q);ao=creux(P,N)
if ELLE:c=peau_visage(P,N,q,m,ao)
else:
    c=np.tile(hexa('dba27b'),(len(P),1));c=mel(c,hexa('e9b98f'),st(q[:,1],.15,.6)*.5)
    g=lambda p,r:np.exp(-(((m-V(*p))/V(*r))**2).sum(1))
    c=mel(c,hexa('d2715a'),.55*g((.42,-.17,.72),(.2,.16,.3))+.6*g((0,-.18,.98),(.16,.12,.16))+.5*st(m[:,0],.72,.82)*(np.abs(q[:,1])<.35))
    c=mel(c,hexa('a4684f'),.22*g((.3,-.08,.8),(.17,.06,.2))+.45*g((.3,.21,.78),(.2,.06,.2)))
    c=mel(c,hexa('9b7463'),.42*st(-q[:,1],.3,.55)*st(q[:,2],-.2,.25)*(1-g((0,-.5,.88),(.2,.09,.25))))       # ombre de barbe
    xb=np.clip(q[:,0]/.25,-1.3,1.3);yl=q[:,1]-(.03*xb*np.abs(xb)+.062*xb**2)
    lv=np.exp(-((yl+.492)/.062)**4)*np.exp(-((q[:,0])/.2)**6)*(q[:,2]>.7);c=mel(c,hexa('b5594f'),.85*lv);c=mel(c,hexa('57211f'),.95*np.exp(-((yl+.487)/.013)**2)*(np.abs(q[:,0])<.235)*(q[:,2]>.7))
    h=q[:,1]-ligne(q[:,2],q[:,0]);deg=st(h,-.12,.42)*(1-(q[:,2]>.35)*(h<.02));cs=hexa('2a1a12');c=mel(c,cs,deg*(.92+.08*bruit(q,30)))   # dégradé sur les côtés
    c=mel(c,hexa('3a2318'),.4*st(q[:,1],-.75,-.2)*0)
    c=c*touche(P,6,.045)[:,None];c=mel(hexa('7a3a2a')*c/hexa('dba27b'),c,ao**.75);c=mel(c,hexa('ffd9b0'),.22*st(N[:,1],.2,.9)*ao)
w=np.maximum(st(P[:,1],3.72,4.36),st(P[:,2],.34,.52));ajoute('peau',o,c,{'tete':w,'buste':1-w})
# --- mains
o=O['main'];P,N=sommets(o),normales(o);ao=creux(P,N);l=(P-C0-.02*D2)@HM.T/KM
c=np.tile(hexa('dba27b'),(len(P),1));c=mel(c,hexa('cf7a60'),.55*st(l[:,1],.62,.85)+.35*np.exp(-((l[:,1]-.47)/.06)**2)*(l[:,2]>.02));c=mel(c,hexa('e8b394'),.45*st(-l[:,2],.03,.09))
c=c*touche(P,8,.05)[:,None];c=mel(hexa('6b2f22')*c/hexa('dba27b'),c,ao)
if ELLE:                                                    # vernis rouge au bout des doigts
    for x_,y_,L_,r_,e_ in[(.148,.45,.36,.062,.13),(.05,.475,.41,.065,.03),(-.05,.46,.38,.062,-.06),(-.143,.42,.3,.054,-.17)]:
        b_=V(x_+np.sin(e_)*(L_+.02),y_-.02+L_*.93,-.035-L_*.28);c=mel(c,hexa('b3142a'),(np.linalg.norm((l-b_)/V(1,1.5,1),axis=1)<.085)*(N@HM.T[:,2]>-.15))
w=st((P-C0)@D2,-.22,.06)
for s in(0,1):
    o2=O['main'] if s else O['main0'];ajoute('peau',o2,c,{f'main_{s}':w,f'avant_{s}':1-w})
# --- chemise
def tissu(P,N,base='e6dcc9',ombre='7d6f78',f=None):
    ao=creux(P,N);k=courbe(f or chemise,P,.09);c=np.tile(hexa(base),(len(P),1))*touche(P,3.2,.035)[:,None];c=mel(hexa(ombre)*c,c,ao**1.15*.92+.08);c=mel(c,hexa('cdbb9b'),.16*np.clip(bruit(P,1.4,7),0,1));c=mel(c,hexa('b5a59c'),.8*st(-k,-1.0,3.2));return mel(c,hexa('fff8ea'),.55*st(k,2.4,6)*ao)
o=O['chemise'];P,N=sommets(o),normales(o);Q=miroir(P);b,t=bras(Q);cc=torse(Q)
wb=lisse(st(cc-b,-.28,.36).astype(F),o,10);wf=lisse(st(t,.84,1.16).astype(F),o,4);d=P[:,0]>0
def pc(P,wb,wf):
    d=P[:,0]>0;p={'buste':1-wb}
    for s in(0,1):k=(d if s else ~d);p[f'bras_{s}']=wb*(1-wf)*k;p[f'avant_{s}']=wb*wf*k
    return p
ajoute('chemise',o,tissu(P,N),pc(P,wb,wf))
o=O['col'];P,N=sommets(o),normales(o);ajoute('chemise',o,tissu(P,N,'f0e8d8',f=col),{'buste':np.ones(len(P),F)})
o=O['manchette'];P,N=sommets(o),normales(o);c=tissu(P,N,'f0e8d8',f=lambda p:manchette(miroir(p)))
for s in(0,1):ajoute('chemise',O['manchette'] if s else O['manchette0'],c,{f'avant_{s}':np.ones(len(P),F)})
# --- cheveux, barbe, sourcils
def poil(P,N,fonce,clair,f):
    ao=creux(P,N);m=.5+.5*np.sin(P[:,0]*f*5+2.5*bruit(P,3,2));c=mel(hexa(fonce),hexa(clair)[None],(.12*m+.3*st(N[:,1]+.35*N[:,2],.3,1.1))*ao**2);return c*(.35+.65*ao)[:,None]
o=O['cheveux'];P,N=sommets(o),normales(o);wt=st(P[:,1],3.35,4.35) if ELLE else np.ones(len(P),F);ajoute('poil',o,poil(P,N,'4a1509','c8602c',7) if ELLE else poil(P,N,'170d08','5b3a26',9),{'tete':wt,'buste':1-wt})
if not ELLE:o=O['barbe'];P,N=sommets(o),normales(o);ajoute('poil',o,poil(P,N,'2a150b','7a4a2b',14),{'tete':np.ones(len(P),F)})
o=O['sourcils'];P,N=sommets(o),normales(o);d=P[:,0]>0;ajoute('poil',o,poil(P,N,*(('3a140a','6b2f18') if ELLE else('170d08','4a2e1d')),16),{'sourcil_1':d*1.,'sourcil_0':(~d)*1.})
# --- nœud papillon
o=O['noeud'];P,N=sommets(o),normales(o);ao=creux(P,N);c=np.tile(hexa('eab54a'),(len(P),1))*touche(P,9,.07)[:,None];ajoute('or',o,mel(hexa('6b3a10')*c,c,ao),{'buste':np.ones(len(P),F)})
# --- gilet de satin noir bordé d'or, boutons dorés
if ELLE:
    o=O['gilet'];P,N=sommets(o),normales(o);ao=creux(P,N);b,t=bras(miroir(P));v=(P[:,1]-encol(P))*.43
    c=np.tile(hexa('2b2733'),(len(P),1))*touche(P,2.6,.1)[:,None];c=mel(c,hexa('6d6580'),.5*st(courbe(gilet,P,.1),.8,4.5)*ao+.16*np.clip(bruit(P,1.3,4),0,1));c=mel(hexa('0c0a10'),c,ao**.9)
    av=(P[:,2]>0);c=mel(c,hexa('3c3648'),.55*av*np.exp(-((v+.055)/.05)**4));c=mel(c,hexa('d9a441'),.95*av*np.exp(-((v+.006)/.017)**4)*(P[:,1]<3.5))
    w=lisse(st(torse(miroir(P))-b,-.28,.36).astype(F),o,10);ajoute('gilet',o,c,pc(P,w,np.zeros(len(P),F)))
    def boutons(P):
        d=None
        for p in BT:e=ell(P,p,(.052,.052,.034));d=e if d is None else np.minimum(d,e)
        return d
    BT=[]
    for y in(1.86,1.52,1.18,.84,.5):
        p=V(0,y,1.3)
        for _ in range(60):p[2]-=np.clip(gilet(p[None])[0],-.1,.3)*.8
        BT.append((0,y,float(p[2])+.012))
    O['boutons']=maille(boutons,(-.1,.4,.2),(.1,1.96,1.0),.012,900,'boutons');o=O['boutons'];P,N=sommets(o),normales(o);ajoute('or',o,np.tile(hexa('eab54a'),(len(P),1))*(.75+.25*st(N[:,1],-.6,.6))[:,None],{'buste':np.ones(len(P),F)})
# --- yeux : iris peint, reflet, paupières mobiles
def nappe(f,nu,nv,ferme=False):
    a=[(i,j) for i in range(nu+1) for j in range(nv+1)];P=np.array([f(i/nu,j/nv) for i,j in a],F);T=[]
    for i in range(nu):
        for j in range(nv):k=i*(nv+1)+j;T+=[(k,k+nv+1,k+1),(k+1,k+nv+1,k+nv+2)]
    return P,np.array(T,np.int32)
for s in(0,1):
    sg=1 if s else -1;ce=TETE+HS*OEIL*V(sg,1,1);rr=RO*HS;ry=-.05*sg
    ang=np.radians([0,6,12.5,13.5,20,27,30.5,32,36,48,62,80,100]);cl=[*(('0b0605','0b0605','0b0605','2f6a3f','3f8a52','1f4d30','0c1a10') if ELLE else('0b0605','0b0605','0b0605','3f2212','532e17','3a1f10','150a06')),'cdbfb0','f4ece0','f1e7da','e6cfc0','c98f7c','a86a58']
    P=[];C=[];T=[];nb=28
    for i,(an,h) in enumerate(zip(ang,cl)):
        for j in range(nb):
            f=2*np.pi*j/nb;v=V(np.sin(an)*np.cos(f),np.sin(an)*np.sin(f),np.cos(an));v=V(v[0]*np.cos(ry)+v[2]*np.sin(ry),v[1],v[2]*np.cos(ry)-v[0]*np.sin(ry));P.append(v);k=hexa(h)
            if 3<=i<=5:k=k*(1.35-.6*np.sin(f))                     # iris plus clair en bas
            C.append(k*(1-.25*st(v[1],.2,.6)))
            if i<len(ang)-1:a,b=i*nb+j,i*nb+(j+1)%nb;T+=[(a,a+nb,b),(b,a+nb,b+nb)]
    P=np.array(P,F);PIECES.append(['oeil',ce+P*rr,P,np.array(C,F),np.array(T,np.int32),{'tete':np.ones(len(P),F)},None])
    v0=V(.2,.27,.94);v0/=np.linalg.norm(v0);X=np.cross(V(0,1,0),v0);X/=np.linalg.norm(X);Y=np.cross(v0,X);k=12;P=np.array([v0]+[v0+.085*(np.cos(a)*X+np.sin(a)*Y) for a in np.arange(k)*2*np.pi/k],F)
    PIECES.append(['reflet',ce+P*rr*1.012,np.tile(v0,(k+1,1)),np.ones((k+1,3),F),np.array([(0,1+i,1+(i+1)%k) for i in range(k)],np.int32),{'tete':np.ones(k+1,F)},None])
    f=lambda a,b:(lambda x,y:V(np.sin(x)*np.cos(y),np.sin(y),np.cos(x)*np.cos(y)))(np.radians(-82+164*a),np.radians(-25+97*b))
    P,T=nappe(f,20,14);y=np.repeat(np.arange(15)[None]/14,21,0).ravel();c=mel(np.tile(hexa('8a4a5c' if ELLE else 'cf9470'),(len(P),1))*(.82+.18*st(y,.1,.5))[:,None],hexa('1a0d08'),1-st(y,.07,.13));PIECES.append(['peau',ce+P*(rr+.015*HS),P,c,T,{f'paup_{s}':np.ones(len(P),F)},None])
    if ELLE:                                                # cils : une frange relevée, plus longue vers l'extérieur, portée par la paupière
        f=lambda a,b:(lambda x,y,r:r*V(np.sin(x)*np.cos(y),np.sin(y),np.cos(x)*np.cos(y)))(np.radians(-66+136*a)*sg,np.radians(-25+(4+26*a)*b*b-8*b*(1-b)),1+b*(.1+.2*a)*(.72+.28*np.cos(a*13*2*np.pi)*b))
        P,T=nappe(f,52,4);K=P/lg(P)[:,None];c=np.tile(hexa('120806'),(len(P),1));PIECES.append(['poil',ce+P*(rr+.016*HS),K,c,np.concatenate([T,T[:,::-1]]),{f'paup_{s}':np.ones(len(P),F)},None])
# --- strass des poignets
P=[];T=[];K=[];g=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],F);gf=[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]
E1=np.cross(D2,V(0,0,1));E1/=np.linalg.norm(E1);E2=np.cross(D2,E1)
for i in range(54):
    t=i*2.39996;p=C0+D2*(-.33+.29*(i/53))+(np.cos(t)*E1+np.sin(t)*E2)*RS;z=.022+.018*rng.random();n0=len(P)*3
    for a,b,k in gf:
        v=np.array([g[a],g[b],g[k]])*z*V(1,1.2,1);n=np.cross(v[1]-v[0],v[2]-v[0]);n/=np.linalg.norm(n)
        if n@v[0]<0:v=v[::-1];n=-n
        T.append((n0,n0+1,n0+2));P.append(p+v);K.append(np.tile(n,(3,1)));n0+=3
P=np.concatenate(P);K=np.concatenate(K);T=np.array(T,np.int32)
for s in(0,1):PIECES.append(['strass',P*V(1 if s else -1,1,1),K*V(1 if s else -1,1,1),np.ones_like(P),T if s else T[:,::-1],{f'avant_{s}':np.ones(len(P),F)},None])
# --- décalques : dos (BLACKJACK et cartes), boutonnière, cartes du col ; dessinés par le jeu
def pose(f,X,Y,dirz,lev=.012):
    z=np.full(X.shape,1.6*dirz,F);p=np.stack([X,Y,z],-1)
    for _ in range(60):p[...,2]-=dirz*np.clip(f(p),-.1,.4)*.8
    e=.02;n=np.stack([f(p+V(e,0,0))-f(p-V(e,0,0)),f(p+V(0,e,0))-f(p-V(0,e,0)),f(p+V(0,0,e))-f(p-V(0,0,e))],-1);n/=lg(n)[...,None];return p+n*lev,n
def decal(nom,f,x0,x1,y0,y1,nx,ny,dirz,uvf,incl=0,c0=None):
    U_,W_=np.meshgrid(np.linspace(0,1,nx+1),np.linspace(0,1,ny+1),indexing='ij');X=(x0+(x1-x0)*U_);Y=(y0+(y1-y0)*W_)
    if c0 is not None:cx,cy=c0;ca,sa=np.cos(incl),np.sin(incl);X,Y=cx+X*ca-Y*sa,cy+X*sa+Y*ca
    p,n=pose(f,X.astype(F),Y.astype(F),dirz);T=[]
    for i in range(nx):
        for j in range(ny):k=i*(ny+1)+j;a=[(k,k+ny+1,k+1),(k+1,k+ny+1,k+ny+2)];T+=a if dirz>0 else [x[::-1] for x in a]
    P=p.reshape(-1,3);PIECES.append([nom,P,n.reshape(-1,3),np.tile(hexa('ffffff'),(len(P),1))*(creux(P,n.reshape(-1,3))*.45+.55)[:,None],np.array(T,np.int32),{'buste':np.ones(len(P),F)},np.stack(uvf(U_.ravel(),W_.ravel()),-1).astype(F)]);return P
H,Wc=1757,2048;vy=lambda y:1-y/H
Pd=decal('dessin',gilet if ELLE else chemise,*((-.62,.62,1.98,3.05) if ELLE else(-1.02,1.02,1.32,3.08)),44,36,-1,lambda a,b:(.25+(1-a-.5)*2*347/Wc,vy(980)+(vy(340)-vy(980))*b))
b_,t_=bras(miroir(Pd));wd=st(torse(miroir(Pd))-b_,-.28,.36);PIECES[-1][5]=pc(Pd,wd,np.zeros(len(Pd),F))
if not ELLE:
    decal('dessin',chemise,-.115,.115,-.3,3.3,5,70,1,lambda a,b:(.75+(a-.5)*2*40/Wc,vy(1757)+(vy(255)-vy(1757))*b))
    for i,(x,y,an) in enumerate([(-.47,3.74,.28),(-.27,3.68,.34),(.27,3.68,-.34),(.47,3.74,-.28)]):decal(f'carte{i}',col,-.062,.062,-.083,.083,4,5,1,lambda a,b:(a,b),an,(x,y))

# ---------------------------------------------------------------- fichier : en-tête JSON, puis tableaux compacts
import json,struct
OS={'buste':(0,0,0),'tete':(0,4.3,-.02)}
for s,g_ in((0,-1),(1,1)):
    m_=V(g_,1,1);OS[f'bras_{s}']=A0*m_;OS[f'avant_{s}']=B0*m_;OS[f'main_{s}']=C0*m_;OS[f'paup_{s}']=TETE+HS*OEIL*m_;OS[f'sourcil_{s}']=TETE+HS*V(.3,.34,.8)*m_
noms=list(OS);mats={}
for p in PIECES:mats.setdefault(p[0],[]).append(p)
ent={'os':[[n,*[round(float(x),4) for x in OS[n]]] for n in noms],'paume':[round(float(x),4) for x in HP],'d1':[float(x) for x in D1],'d2':[float(x) for x in D2],'pieces':[]};blob=b''
def met(a):
    global blob
    blob+=b'\0'*(-len(blob)%4);k=len(blob);blob+=a.tobytes();return k
nv=nt=0
for nom,ps in mats.items():
    P=np.concatenate([p[1] for p in ps]);N=np.concatenate([p[2] for p in ps]);C=np.concatenate([p[3] for p in ps]);T=[];b=0
    J=np.zeros((len(P),2),np.uint8);Wg=np.zeros(len(P),np.uint8)
    for p in ps:
        T.append(p[4]+b);W=np.zeros((len(p[1]),len(noms)),F)
        for k,w in p[5].items():W[:,noms.index(k)]=w
        i=np.argsort(-W,1)[:,:2];v=np.take_along_axis(W,i,1);J[b:b+len(W)]=i;Wg[b:b+len(W)]=np.round(255*v[:,0]/np.maximum(v.sum(1),1e-6));b+=len(W)
    T=np.concatenate(T);lo,hi=P.min(0),P.max(0);et=np.maximum(hi-lo,1e-6);N=N/np.maximum(lg(N)[:,None],1e-6)
    e={'m':nom,'n':len(P),'t':len(T),'lo':[float(x) for x in lo],'et':[float(x) for x in et],'p':met(np.round((P-lo)/et*65535).astype(np.uint16)),'no':met(np.round(N*127).astype(np.int8)),'c':met(np.round(np.clip(C,0,1)*255).astype(np.uint8)),'j':met(J),'w':met(Wg),'i':met(T.astype(np.uint16 if len(P)<65536 else np.uint32))}
    if ps[0][6] is not None:e['uv']=met(np.concatenate([p[6] for p in ps]).astype(F))
    ent['pieces'].append(e);nv+=len(P);nt+=len(T)
h=json.dumps(ent,separators=(',',':')).encode();h+=b' '*(-len(h)%4)
d='../modeles';os.makedirs(d,exist_ok=True);nom=('croupiere' if ELLE else 'croupier')+('-tv' if 'tv' in ARG else '')+'.bin';open(d+'/'+nom,'wb').write(struct.pack('<I',len(h))+h+blob)
print(nom,round((len(h)+len(blob))/1e3),'Ko',nv,'sommets',nt,'triangles',round(time.time()-T0,1),'s')
