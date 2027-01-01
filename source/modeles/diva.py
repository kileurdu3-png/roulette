# La diva : robe, paillettes, gants et bijoux. Chargé par croupier_suite.py, seulement pour elle.
# La robe et ses paillettes sont peintes en gris clair : c'est le jeu qui leur donne leur rouge (et l'or du tour shiny).
TELE='tv' in ARG
def gris(k):return np.repeat(np.clip(k,0,1)[:,None],3,1)
ao=creux(P,N);k=courbe(chemise,P,.09);c=(.42+.5*ao)*touche(P,3.2,.05)*(1-.35*st(-k,-1.,3.))+.16*st(k,2.,6.)*ao
pr=pc(P,wb,np.zeros(len(P),F));ajoute('robe',o,gris(c),pr)
# --- paillettes : de petits disques posés sur la robe, chacun penché à sa façon
pas,ray,cotes_=(.1,.066,4) if TELE else(.066,.045,6)
ordre=np.argsort(rng.random(len(P)));haut=(P[:,1]>1.0);pris={};G_=[]
for i in ordre:
    if not haut[i] or ao[i]<.25:continue
    k_=tuple(np.floor(P[i]/pas).astype(int));libre_=True
    for a in(-1,0,1):
        for b_ in(-1,0,1):
            for e_ in(-1,0,1):
                for j in pris.get((k_[0]+a,k_[1]+b_,k_[2]+e_),()):
                    if ((P[i]-P[j])**2).sum()<pas*pas*.8:libre_=False;break
    if libre_:pris.setdefault(k_,[]).append(i);G_.append(i)
G_=np.array(G_)
bord=(P[G_,1]>3.18)&(np.hypot(P[G_,0],P[G_,2])<.75);bas_=P[G_,1]<1.9;tir=rng.random(len(G_));dore=(bord&(tir<.35))|(tir<.05)|(bas_&(tir<.22))
for mat,choix in(('paillette',~dore),('or',dore)):
    S_=G_[choix];n=len(S_)
    nn=N[S_]+.3*rng.normal(size=(n,3)).astype(F);nn/=lg(nn)[:,None];ex=np.cross(nn,V(.3,.9,.2));ex/=lg(ex)[:,None];ey=np.cross(nn,ex);tr=rng.random(n)*6.28
    A_=np.stack([P[S_]+N[S_]*.02+ray*(np.cos(tr+2*np.pi*q_/cotes_)[:,None]*ex+np.sin(tr+2*np.pi*q_/cotes_)[:,None]*ey) for q_ in range(cotes_)],1)
    b0=np.arange(n)*cotes_;T_=np.concatenate([np.stack([b0,b0+q_,b0+q_+1],1) for q_ in range(1,cotes_-1)]).astype(np.int32)
    lum=(.5+.5*rng.random(n))*(.35+.65*ao[S_]);co=gris(lum) if mat=='paillette' else hexa('e2a238' if TELE else 'ffcf6a')*(.45+.55*lum)[:,None]
    PIECES.append([mat,A_.reshape(-1,3).astype(F),np.repeat(nn,cotes_,0),np.repeat(co,cotes_,0),T_,{q_:np.repeat(v_[S_],cotes_) for q_,v_ in pr.items()},None])
print('paillettes',len(G_))
# --- gants
o=O['gant'];P,N=sommets(o),normales(o);b,t=bras(P);c=satin(P,N,creux(P,N),gant);wf=lisse(st(t,.84,1.16).astype(F),o,4)
for s in(0,1):ajoute('gant',O['gant'] if s else O['gant0'],c,{f'bras_{s}':1-wf,f'avant_{s}':wf})
# --- or : bracelets, ourlets des manches, ceinture
def dorure(P,N,f):
    a=creux(P,N);c=np.tile(hexa('d8982c' if TELE else 'eab54a'),(len(P),1))*touche(P,8,.07)[:,None];return mel(hexa('6b3a10')*c,c,a)
for nom_,f_,os_ in(('manchette',manchette,'avant'),('ourlet',ourlet,'bras')):
    o=O[nom_];P,N=sommets(o),normales(o);c=dorure(P,N,f_)
    for s in(0,1):ajoute('or',O[nom_] if s else O[nom_+'0'],c,{f'{os_}_{s}':np.ones(len(P),F)})
o=O['ceinture'];P,N=sommets(o),normales(o);ajoute('or',o,dorure(P,N,ceinture),{'buste':np.ones(len(P),F)})
# --- fleur des cheveux
o=O['fleur'];P,N=sommets(o),normales(o);a_=creux(P,N);ajoute('robe',o,gris((.5+.6*a_)*touche(P,7,.06)),{'tete':np.ones(len(P),F)})
# --- perles, anneaux, pierres
def perle(c,r,nu=6 if TELE else 8,nv=4 if TELE else 6):
    f=lambda a,b:V(np.cos(2*np.pi*a)*np.sin(np.pi*b),np.cos(np.pi*b),np.sin(2*np.pi*a)*np.sin(np.pi*b));p=np.array([f(i/nu,j/nv) for i in range(nu+1) for j in range(nv+1)],F);t=[]
    for i in range(nu):
        for j in range(nv):
            k=i*(nv+1)+j
            if j<nv-1:t.append((k+1,k+nv+1,k+nv+2))
            if j>0:t.append((k,k+nv+1,k+1))
    return p*r+c,p,np.array(t,np.int32)
def anneau(c,R_,r,X_,Y_,nu=14 if TELE else 26,nv=5 if TELE else 8):
    Z_=np.cross(X_,Y_);p=[];n=[];t=[]
    for i in range(nu):
        a=2*np.pi*i/nu;d=np.cos(a)*X_+np.sin(a)*Y_
        for j in range(nv):b=2*np.pi*j/nv;m=np.cos(b)*d+np.sin(b)*Z_;n.append(m);p.append(c+d*R_+m*r);k=((i+1)%nu)*nv;l=(j+1)%nv;t+=[(i*nv+j,k+j,i*nv+l),(i*nv+l,k+j,k+l)]
    return np.array(p,F),np.array(n,F),np.array(t,np.int32)
def pierre(c,r):
    """pierre taillée, allongée vers le bas"""
    p=[];n=[];t=[]
    for a,b,k_ in[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]:
        g6=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1.3,0),(0,0,.7),(0,0,-.7)],F);v=g6[[a,b,k_]]*r;m=np.cross(v[1]-v[0],v[2]-v[0]);m/=np.linalg.norm(m)
        if m@v[0]<0:v=v[::-1];m=-m
        b0=len(p);p+=list(v+c);n+=[m]*3;t.append((b0,b0+1,b0+2))
    return np.array(p,F),np.array(n,F),np.array(t,np.int32)
def pose_bijou(mat,g3,os_,sg=0,teinte='d8982c' if TELE else 'f0bc50'):
    """sg=1 : pose aussi le bijou en miroir de l'autre côté"""
    for s in((1,0) if sg else(1,)):
        p,n,t=g3;m=V(1 if s else -1,1,1);v=p[t];sens=(np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0])*n[t].mean(1)).sum(1).mean();t2=t if sens>0 else t[:,::-1]
        h=.62+.38*st(n[:,1],-.7,.5);c=hexa(teinte)*h[:,None] if mat=='or' else gris(h)
        PIECES.append([mat,p*m,n*m,c.astype(F),t2 if s else t2[:,::-1],{os_+(f'_{s}' if os_ in('main','avant') else ''):np.ones(len(p),F)},None])
# collier : trois rangs qui tombent sur la robe
for rang_,(rx,rz,rp) in enumerate([(.36,.34,.046),(.47,.43,.058),(.59,.51,.072)]):
    a=np.linspace(-np.pi,np.pi,1200);p=np.stack([rx*np.sin(a),np.full_like(a,4.1),rz*np.cos(a)-.04],-1).astype(F)
    for _ in range(90):p[:,1]-=np.clip(chemise(p,True),-.05,.2)*.7
    p=p[p[:,2]>-.2];l=np.concatenate([[0],np.cumsum(np.maximum(lg(np.diff(p,axis=0)),0))]);nb_=int(l[-1]/(2.02*rp))|1
    for x_ in np.linspace(0,l[-1],nb_):pose_bijou('or',perle(np.array([np.interp(x_,l,p[:,i]) for i in range(3)],F)+V(0,rp*.55,rp*.45),rp),'buste')
    if rang_==2:m_=p[np.argmax(p[:,2])]
c_=V(0,m_[1]-.16,0);c_[2]=1.3
for _ in range(60):c_[2]-=np.clip(chemise(c_[None],True)[0],-.1,.3)*.8
n_=np.array([chemise((c_+e)[None],True)[0]-chemise((c_-e)[None],True)[0] for e in np.eye(3,dtype=F)*.05]);n_[0]=0;n_/=np.linalg.norm(n_);pose_bijou('paillette',pierre(c_+n_*.1,.115),'buste');pose_bijou('or',anneau(c_+n_*.075,.14,.028,V(1,0,0),np.cross(n_,V(1,0,0))),'buste')
# boucles d'oreilles : une perle, un grand anneau, une pierre
e_=TETE+HS*V(.775,-.17,.02)
pose_bijou('or',perle(e_,.062),'tete',1);pose_bijou('or',anneau(e_+V(.01,-.235,.0),.165,.028,V(.94,0,.34),V(0,1,0)),'tete',1);pose_bijou('paillette',pierre(e_+V(.01,-.24,.0),.085),'tete',1)
# bague par-dessus le gant
q_=V(.05,.6,-.005);p_=(q_*KM)@HM+C0+.02*D2;pose_bijou('or',anneau(p_,.072*KM,.02,HM[0],HM[2]),'main',1);pose_bijou('paillette',pierre(p_+HM[2]*.1*KM,.062),'main',1)
# cœur de la fleur
pose_bijou('or',perle(TETE+(FL+FN*.17)*HS,.055),'tete')
# la suite du script attend ces noms
P,N=sommets(O['chemise']),normales(O['chemise'])
