# La roue, modelée, peinte et éclairée une fois pour toutes dans Blender (le jeu n'a plus de lumière à calculer dessus) :
#   python modeles/roue_images.py avant ; blender -b --factory-startup -P modeles/roue.py ; python modeles/roue_images.py apres
#   -> ../modeles/roue.bin, roue-bol.webp, roue-rotor.webp, roue-lumiere.webp, table.webp, or.webp, bille.webp
# Repère du jeu : x à droite, y en haut, z vers le joueur ; ici z en haut et y = -z du jeu. Le numéro i est à l'angle a=i*PAS, en (sin a, cos a).
import bpy,math,os,json,struct,time
import numpy as np
from mathutils import Vector
T0=time.time();ICI=os.path.dirname(os.path.abspath(__file__));SORTIE=os.path.join(ICI,'..','..','modeles');PAS=2*math.pi/37
ORDRE=[0,32,15,19,4,21,2,25,17,34,6,27,13,36,11,30,8,23,10,5,24,16,33,1,20,14,31,9,22,18,29,7,28,12,35,3,26];ROUGES={1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36}
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete()
S=bpy.context.scene;S.render.engine='CYCLES';S.view_settings.view_transform='Standard';C=bpy.context
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
srgb=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-6)**(1/2.4)-.055)
hx=lambda h:np.array([int(h[i:i+2],16)/255 for i in(0,2,4)])
st=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
mel=lambda a,b,k:a*(1-k[...,None])+b*k[...,None]
rng=np.random.default_rng(5)
def grain(h,w,sy,sx):
    """bruit qui se raccorde sur le tour, étiré selon sy, sx (en pixels)"""
    f=np.fft.rfft2(rng.standard_normal((h,w)));y=np.fft.fftfreq(h)[:,None];x=np.fft.rfftfreq(w)[None];n=np.fft.irfft2(f*np.exp(-((y*sy)**2+(x*sx)**2)*10),(h,w));return n/n.std()

# ---------------------------------------------------------------- formes
def courbe(P,n):
    P=np.array([P[0]]+list(P)+[P[-1]],float);o=[]
    for i in range(1,len(P)-2):
        a,b,c,d=P[i-1:i+3]
        for t in np.linspace(0,1,n,endpoint=False):o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o+[P[-2]])
def objet(nom,V,Fa,UV=None,lisse=True):
    d=bpy.data.meshes.new(nom);d.from_pydata([tuple(v) for v in V],[],[tuple(int(i) for i in f) for f in Fa]);d.update()
    if UV is not None:
        u=d.uv_layers.new(name='uv');i=np.empty(len(d.loops),np.int32);d.loops.foreach_get('vertex_index',i);u.data.foreach_set('uv',np.asarray(UV,np.float32)[i].ravel())
    d.polygons.foreach_set('use_smooth',[lisse]*len(d.polygons));o=bpy.data.objects.new(nom,d);S.collection.objects.link(o);return o
def revolution(nom,P,n):
    """profil (rayon, hauteur) du dehors vers le dedans ; uv = (angle/tour, longueur le long du profil)"""
    P=np.asarray(P,float);k=len(P);s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];s/=s[-1];V=[];U=[];Fa=[]
    for i in range(n+1):
        a=2*math.pi*i/n
        for(r,z),v in zip(P,s):V.append((r*math.sin(a),r*math.cos(a),z));U.append((i/n,v))
    for i in range(n):
        for j in range(k-1):q=i*k+j;Fa.append((q,q+1,q+k+1,q+k))
    return objet(nom,V,Fa,U),s
def tore(r,t,z,n=96,m=8):
    V=[];Fa=[]
    for i in range(n):
        a=2*math.pi*i/n
        for j in range(m):b=2*math.pi*j/m;q=r+t*math.cos(b);V.append((q*math.sin(a),q*math.cos(a),z+t*math.sin(b)))
    for i in range(n):
        for j in range(m):Fa.append((i*m+j,i*m+(j+1)%m,((i+1)%n)*m+(j+1)%m,((i+1)%n)*m+j))
    return V,Fa
def tourne(P,n):
    V=[];Fa=[];k=len(P)
    for i in range(n):
        a=2*math.pi*i/n
        for r,z in P:V.append((r*math.sin(a),r*math.cos(a),z))
    for i in range(n):
        for j in range(k-1):Fa.append((i*k+j,i*k+j+1,((i+1)%n)*k+j+1,((i+1)%n)*k+j))
    return V,Fa
def place(VF,f):return[f(Vector(v)) for v in VF[0]],VF[1]
def unis(L):
    V=[];Fa=[]
    for v,f in L:b=len(V);V+=[tuple(x) for x in v];Fa+=[tuple(i+b for i in q) for q in f]
    return V,Fa
def autour(a,r,z):
    """repère posé au rayon r, angle a : x tangent, y vers le dehors, z en haut"""
    return lambda v:Vector(((r+v.y)*math.sin(a)+v.x*math.cos(a),(r+v.y)*math.cos(a)-v.x*math.sin(a),z+v.z))
def gemme(l,w,h):
    """losange d'or à facettes, sommet aplati"""
    V=[(0,l,0),(w,0,0),(0,-l,0),(-w,0,0),(0,l*.5,h),(w*.5,0,h),(0,-l*.5,h),(-w*.5,0,h)];return V,[(4,5,6,7)][:1]and[(7,6,5,4),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
PB=np.concatenate([courbe([(2.93,0),(3.13,.03),(3.25,.14),(3.285,.32),(3.24,.5),(3.13,.63),(2.99,.69),(2.86,.685),(2.77,.635),(2.72,.56)],3)[:-1],courbe([(2.72,.56),(2.67,.46),(2.61,.4),(2.52,.375),(2.42,.36)],2)[:-1],[(2.42,.36),(2.2,.3),(2.0,.245),(1.935,.222)]])
PR=np.array([(1.935,.23),(1.62,.2),(1.6,.19),(1.58,.09),(1.3,.075),(1.25,.17),(1.24,.178),(1.05,.235),(.8,.33),(.55,.43),(.42,.49),(.3,.52),(.05,.53)])
bol,sB=revolution('bol',PB,120);rotor,sR=revolution('rotor',PR,111)
fixe=[tore(2.725,.036,.57),tore(3.275,.026,.3),tore(1.94,.028,.234)]
for i in range(8):
    a=(i+.5)*math.pi/4;pente=.27;g=gemme(.19,.085,.06) if i%2 else gemme(.085,.19,.06);f=autour(a,2.2,.302);fixe.append(place(g,lambda v:f(Vector((v.x,v.y*math.cos(pente)-v.z*math.sin(pente),v.y*math.sin(pente)+v.z*math.cos(pente))))))
TOUR=courbe([(.41,.485),(.44,.53),(.4,.575),(.29,.6),(.2,.64),(.15,.71),(.155,.77),(.22,.83),(.265,.9),(.26,.98),(.2,1.05),(.12,1.09),(.095,1.13),(.13,1.18),(.145,1.25),(.11,1.32),(0,1.36)],2);TOUR[:,0]=np.maximum(TOUR[:,0],0)
axe=[tourne(TOUR,32)];bras=[]
BR=[(.05,0),(.05,.03),(.036,.05),(.034,.2),(.05,.23),(.052,.26),(.036,.29),(.034,.36),(.055,.38),(.085,.42),(.098,.48),(.085,.54),(.05,.58),(.02,.6),(0,.605)]
for i in range(4):
    a=i*math.pi/2+.3;f=autour(-a+math.pi,.22,.94) if False else autour(math.pi-a,.22,.94);bras.append(place(tourne(BR,12),lambda v:f(Vector((v.x,v.z,v.y)))))
anneaux=[tore(1.6,.018,.205,111,6),tore(1.25,.026,.18,111,6),tore(1.93,.016,.236,111,6),tore(.42,.02,.492,48,6)];cloisons=[]
for i in range(37):
    f=autour((i+.5)*PAS,1.43,.07);L,w,h=.165,.0125,.135;V=[(-w,-L,0),(w,-L,0),(w,L,0),(-w,L,0),(-w*.55,-L,h*.8),(w*.55,-L,h*.8),(w*.55,L,h),(-w*.55,L,h)];cloisons.append(([f(Vector(v)) for v in V],[(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]))
Ofixe=objet('fixe',*unis(fixe));Oaxe=objet('axe',*unis(axe));Obras=objet('bras',*unis(bras));Oann=objet('anneaux',*unis(anneaux));Oclo=objet('cloisons',*unis(cloisons),lisse=False)
for o in(Ofixe,Oaxe,Obras,Oann,Oclo):                       # faces tournées vers le dehors
    C.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT');o.select_set(False)
X0,X1,ZT,WX=-12.7,6.3,4.1,-8.6
drap=objet('drap',[(X0-WX,-ZT,0),(X1-WX,-ZT,0),(X1-WX,ZT,0),(X0-WX,ZT,0)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],False)
def bord():
    R=1.4;P=[]
    for cx,cy,a in((X1-R,ZT-R,0),(X0+R,ZT-R,90),(X0+R,-ZT+R,180),(X1-R,-ZT+R,270)):
        for i in range(9):t=math.radians(a+i/8*90);P.append((cx+R*math.cos(t)-WX,cy+R*math.sin(t)))
    c=bpy.data.curves.new('b','CURVE');c.dimensions='3D';s=c.splines.new('POLY');s.points.add(len(P)-1);s.use_cyclic_u=True
    for q,(x,y) in zip(s.points,P):q.co=(x,y,.06,1)
    c.bevel_depth=.36;o=bpy.data.objects.new('bord',c);S.collection.objects.link(o);return o
Obord=bord()

# ---------------------------------------------------------------- lumière de la salle
def matiere(nom,coul=(1,1,1),rug=1,metal=0,spec=0,image=None):
    m=bpy.data.materials.new(nom);m.use_nodes=True;p=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED');p.inputs['Base Color'].default_value=(*coul,1);p.inputs['Roughness'].default_value=rug;p.inputs['Metallic'].default_value=metal;p.inputs['Specular IOR Level'].default_value=spec;return m
def lampe(x,y,z,w,h,c,i,cible=(0,0,0)):
    d=bpy.data.lights.new('l','AREA');d.shape='RECTANGLE';d.size,d.size_y=w,h;d.color=lin(hx(c));d.energy=i;o=bpy.data.objects.new('l',d);p=Vector((x,-z,y));o.location=p;o.rotation_euler=(Vector(cible)-p).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o);return o
lampe(-3.6,10,-4.05,2.6,2.6,'ffe6c0',1500);lampe(0,9,-1,7,3,'ffdfae',260);lampe(-9,4,-4,1.2,6,'ffc98a',330);lampe(9,4,-3,1.2,6,'ffc98a',300);lampe(5,5,9,5,2,'a9c4ff',90);lampe(-6,6,8,3,2,'ffe8c8',120)
for i in range(8):a=i/8*6.283;lampe(math.cos(a)*4,7.5,math.sin(a)*4,.4,.4,'fff0d0',26)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;next(n for n in w.node_tree.nodes if n.type=='BACKGROUND').inputs[0].default_value=(.2,.14,.1,1)
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);S.collection.objects.link(cam);S.camera=cam;EL=.92;cam.location=(0,-math.cos(EL)*12.6,math.sin(EL)*12.6);cam.rotation_euler=(Vector((0,0,.2))-cam.location).to_track_quat('-Z','Y').to_euler();cd.angle=math.radians(40)
BLANC=matiere('blanc',(.8,.8,.8));OR=matiere('or',tuple(lin(hx('f3b64a'))),.27,1,.5);VERNIS=matiere('vernis',(0,0,0),.2,0,.55);DRAP=matiere('drap',tuple(lin(hx('0c5237'))));CUIR=matiere('cuir',tuple(lin(hx('4a0f16'))),.5,0,.3);BOIS=matiere('bois',tuple(lin(hx('5a2010'))),.35,0,.4)
def met(o,m):o.data.materials.clear();o.data.materials.append(m)
for o in(Ofixe,Oaxe,Obras,Oann,Oclo):met(o,OR)
met(bol,BOIS);met(rotor,BOIS);met(drap,DRAP);met(Obord,CUIR)
S.render.bake.view_from='ACTIVE_CAMERA';S.render.bake.margin=4;S.render.bake.use_clear=True
def cuire(o,m,w,h,genre='COMBINED',n=96,caches=()):
    im=bpy.data.images.new('cuisson',w,h,float_buffer=True);im.colorspace_settings.name='Non-Color';N=m.node_tree.nodes;t=N.new('ShaderNodeTexImage');t.image=im;N.active=t
    avant=[s.material for s in o.material_slots];met(o,m);S.cycles.samples=n
    for c in caches:c.hide_render=True
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);C.view_layer.objects.active=o;bpy.ops.object.bake(type=genre)
    for c in caches:c.hide_render=False
    a=np.empty(w*h*4,np.float32);im.pixels.foreach_get(a);N.remove(t);bpy.data.images.remove(im);met(o,avant[0]);print('  cuit',o.name,genre,w,h,round(time.time()-T0,1),flush=True);return a.reshape(h,w,4)[...,:3].astype(float)
def doux(a,sy,sx):
    """flou qui se raccorde sur le tour"""
    h,w=a.shape[:2];x=np.fft.fftfreq(w);gx=np.exp(-2*(np.pi*x*sx)**2)[None,:,None];a=np.fft.ifft(np.fft.fft(a,axis=1)*gx,axis=1).real
    if sy:k=int(3*sy)+1;g=np.exp(-.5*(np.arange(-k,k+1)/sy)**2);g/=g.sum();b=np.pad(a,((k,k),(0,0),(0,0)),'edge');a=sum(g[i]*b[i:i+h] for i in range(2*k+1))
    return a
def grand(a,h,w):
    """agrandit en lissant"""
    H,W=a.shape[:2];y=np.clip((np.arange(h)+.5)*H/h-.5,0,H-1);x=(np.arange(w)+.5)*W/w-.5;y0=np.floor(y).astype(int);y1=np.minimum(y0+1,H-1);x0=np.floor(x).astype(int)%W;x1=(x0+1)%W;fy=(y-y0)[:,None,None];fx=(x-np.floor(x))[None,:,None]
    return(a[y0][:,x0]*(1-fx)+a[y0][:,x1]*fx)*(1-fy)+(a[y1][:,x0]*(1-fx)+a[y1][:,x1]*fx)*fy
def ecrit(nom,a,q=90,png=False):
    """a : lignes dans l'ordre des uv (ligne 0 = v 0), déjà en sRGB"""
    h,w=a.shape[:2];np.save(os.path.join(ICI,'..','tvsrc',nom+'.npy'),np.round(np.clip(a,0,1)*255).astype(np.uint8))

# ---------------------------------------------------------------- peinture
W,H=4096,512;v=(np.arange(H)+.5)/H;ang=(np.arange(W)+.5)/W*2*math.pi
def champ(P,s):return np.interp(v,s,P[:,0])[:,None]*np.ones((1,W)),np.interp(v,s,P[:,1])[:,None]*np.ones((1,W))
def bois(f,m,c,sx=420,sy=3):
    n=grain(H,W,sy,sx)+.5*grain(H,W,2,120)+.7*grain(H,W,30,300);n=n/1.3;a=mel(hx(m)*np.ones((H,W,3)),hx(f),st(-n,-.1,1.7));a=mel(a,hx(c),.75*st(n,.3,2.2));return a*(1+.05*grain(H,W,10,14))[...,None]
R,Z=champ(PB,sB);px=1/(H/ (np.hypot(*np.diff(PB,axis=0).T).sum()));A=ang[None]*np.ones((H,1))
dessus=Z>.58
c=bois('3a0f06','74260f','b85a28');piste=bois('1d0703','451508','8a3a1a',700);c=mel(c,piste,st(-R,-2.72,-2.70)*1.)
tabl=bois('3d1207','7c2f13','c06a33',60,60);k=(np.floor(A/(2*math.pi)*16)%2);tabl=tabl*(.82+.3*k)[...,None];c=mel(c,tabl,st(-R,-2.425,-2.405))
def filet(c,d,e,coul='e8b64c'):return mel(c,hx(coul)*(1+.08*grain(H,W,3,3))[...,None],1-st(np.abs(d),e*.55,e))
# marqueterie du bord : losanges de nacre et d'ébène cernés d'or
t=(A/(2*math.pi)*48)%1-.5;rr=(R-2.975)/.085;d=np.abs(t)*2.1+np.abs(rr);n=np.floor(A/(2*math.pi)*48)%2;zone=dessus*(np.abs(rr)<1.35)
bande=mel(bois('140604','2b0d07','4d1c0e'),hx('efe2c4')*(1+.05*grain(H,W,8,8))[...,None],(d<.86)*(n==0)*1.);bande=mel(bande,hx('8d1220')*(1+.08*grain(H,W,8,8))[...,None],(d<.86)*(n==1)*1.);bande=filet(bande,d-.9,.13)
c=mel(c,bande,(zone*(np.abs(rr)<1.3))*1.);c=filet(c,np.where(dessus,np.abs(rr)-1.35,9),.13)
c=filet(c,np.where(R<2.41,np.abs(((A/(2*math.pi)*16)%1)-.5)-.5,9)*R*2*math.pi/16,.008,'c9963c')
# usure : arêtes éclaircies, trace de la bille, creux encrassés
c=mel(c,hx('d98a4e'),.28*st(grain(H,W,3,40),.4,2)*np.exp(-((R-2.93)/.05)**2)*(~zone));c=mel(c,hx('c98a58'),.24*st(grain(H,W,1.5,900),.2,1.8)*np.exp(-((R-2.56)/.055)**2));c=mel(c,hx('120402'),.55*np.exp(-((R-2.69)/.02)**2)+.5*np.exp(-((R-1.95)/.025)**2)+.5*st(-Z,-.1,0))
albB=np.clip(c,0,1)
# rotor
R,Z=champ(PR,sR);long=np.hypot(*np.diff(PR,axis=0).T).sum();num=np.round(A/PAS).astype(int)%37;coul=np.array([0 if o==0 else 1 if o in ROUGES else 2 for o in ORDRE])[num]
em=np.array([hx('0a7a3a'),hx('c20d22'),hx('14100f')])[coul];fond=np.array([hx('075c2c'),hx('8e0a1a'),hx('0d0a0a')])[coul];n=grain(H,W,16,26);n2=grain(H,W,5,7)
c=em*(1+.1*n+.05*n2)[...,None];c=mel(c,em*.45,.6*st(np.abs(((A/PAS+.5)%1)-.5),.36,.5));c=mel(c,fond*(1+.12*n)[...,None],st(-R,-1.6,-1.59))
cone=bois('2a0c05','5d1e0c','96431e',60,40);clair=bois('7a3413','b0602a','e0a05c',60,40);et=np.abs(((A/(2*math.pi)*8+.5)%1)-.5)*2;bordE=.5+.66*(1-et)**1.25;et2=np.abs(((A/(2*math.pi)*8)%1)-.5)*2;bordE2=.46+.44*(1-et2)**1.3
dE=(R-bordE);cone=mel(cone,hx('1c0804')*(1+.1*n2)[...,None],st(-(R-bordE2),-.006,.006));cone=mel(cone,clair,st(-dE,-.006,.006));cone=mel(cone,bois('3a1207','7a2b12','a9502a',60,40),st(-dE,-.006,.006)*(((A/(2*math.pi)*16)%2)>1));cone=filet(cone,dE,.016);cone=filet(cone,np.where(dE>0,R-bordE2,9),.012,'b98632')
cone=filet(cone,R-1.17,.016);cone=filet(cone,R-1.2,.01,'b98632');c=mel(c,cone,st(-R,-1.245,-1.235))
tx=np.load(os.path.join(ICI,'..','tvsrc','chiffres.npy'))/255.;c=mel(c,hx('1a0505'),.55*np.clip(np.roll(tx,(3,3),(0,1))-tx,0,1));c=mel(c,hx('fff3d6')*(1+.03*n2)[...,None],tx*(1-.18*st(n2,1,2.4)))
c=filet(c,np.where(R>1.61,np.abs(((A/PAS)%1)-.5)*PAS*R,9),.011)
albR=np.clip(c,0,1)

# ---------------------------------------------------------------- cuisson de la lumière
tous=(Ofixe,Oaxe,Obras,Oann,Oclo)
ER=cuire(rotor,BLANC,1024,128,caches=(Obras,Oclo),n=192)/.8;GR=cuire(rotor,VERNIS,1024,128,caches=(Obras,Oclo),n=128);AO=cuire(rotor,BLANC,4096,256,'AO',48)
EB=cuire(bol,BLANC,2048,256,n=160,caches=(Obras,))/.8;GB=cuire(bol,VERNIS,2048,256,n=160,caches=(Obras,))
ech=.9
# le tapis a sa propre lumière : un lustre au milieu de la table, et la même grande lampe à gauche pour l'ombre de la roue
for o in S.objects:
    if o.type=='LIGHT':o.hide_render=True
L2=[lampe(-3.6,10,-4.05,2.6,2.6,'ffe6c0',1400),lampe(7.6,10,-1,10,5,'ffe2b4',2300,cible=(7.6,0,0))];ED=cuire(drap,BLANC,1024,512,n=160,caches=(Obras,))/.8;ED*=1.08/ech/ED[200:312,560:860].mean();[bpy.data.objects.remove(o) for o in L2]
for o in S.objects:
    if o.type=='LIGHT':o.hide_render=False;print('échelle de lumière',ech,'drap',ED.mean(),'rotor',(ER*ech).mean(),'bol',(EB*ech).mean())
tonal=lambda x:np.where(x<.7,x,.7+.3*(1-np.exp(-(x-.7)/.3)))
ecrit('roue-bol',srgb(tonal(lin(albB)*grand(doux(EB,1,1.5),H,W)*ech*1.08+grand(doux(GB,.8,1.2),H,W)*ech*.8)))
ecrit('roue-rotor',srgb(lin(albR)*(.25+.75*np.clip(grand(doux(AO,.5,1),H,W)*1.25,0,1))))
ecrit('roue-lumiere',np.sqrt(np.clip(np.concatenate([doux(ER,1,3)*ech/2,doux(GR,1,3)*ech*.7/2]),0,1)))
ecrit('table',np.sqrt(np.clip(ED*ech/2,0,1)))
# --- ombre des creux sur l'or, par sommet
def ombres(o):
    a=o.data.color_attributes.new('ao','FLOAT_COLOR','POINT');o.data.color_attributes.active_color=a;S.render.bake.target='VERTEX_COLORS';S.cycles.samples=64
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);C.view_layer.objects.active=o;bpy.ops.object.bake(type='AO');S.render.bake.target='IMAGE_TEXTURES';b=np.empty(len(o.data.vertices)*4,np.float32);a.data.foreach_get('color',b);return b.reshape(-1,4)[:,0]
OMB={o.name:ombres(o) for o in tous}
# --- l'or et la bille : une boule éclairée comme la roue, que le jeu colle sur toutes les pièces
for o in list(S.objects):
    if o.type in('MESH','CURVE'):o.hide_render=True
bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=64,radius=1,location=(0,0,3));b=C.object;bpy.ops.object.shade_smooth();cd.type='ORTHO';cd.ortho_scale=2.0;cam.location=Vector((0,0,3))+Vector((0,-math.cos(EL),math.sin(EL)))*8;S.render.film_transparent=False;S.render.resolution_x=S.render.resolution_y=256;S.cycles.samples=256
solb=objet('sol',[(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)]);met(solb,matiere('sombre',(.035,.012,.006)));solb.location.z=1.2
def boule(nom,m,k):
    met(b,m);S.render.image_settings.file_format='OPEN_EXR';S.render.filepath=os.path.join(ICI,'..','tvsrc','boule.exr');bpy.ops.render.render(write_still=True);im=bpy.data.images.load(S.render.filepath);a=np.empty(256*256*4,np.float32);im.pixels.foreach_get(a);bpy.data.images.remove(im);a=a.reshape(256,256,4)[...,:3]*ech*k
    y,x=np.mgrid[0:256,0:256];d=np.hypot(x-127.5,y-127.5);s=np.minimum(1,122/np.maximum(d,1));X=np.clip((127.5+(x-127.5)*s).round().astype(int),0,255);Y=np.clip((127.5+(y-127.5)*s).round().astype(int),0,255);ecrit(nom,srgb(tonal(a[Y,X])))
boule('or',OR,1.25);IV=matiere('ivoire',tuple(lin(hx('fff4dc'))),.16,0,.6);boule('bille',IV,1.0)

# ---------------------------------------------------------------- fichier
ent={'pieces':[]};blob=b''
def pose(a):
    global blob
    blob+=b'\0'*(-len(blob)%4);k=len(blob);blob+=a.tobytes();return k
def piece(nom,L):
    PP=[];NN=[];UU=[];CC=[];TT=[];b=0
    for o in L:
        d=o.data;n=len(d.vertices);P=np.empty(n*3,np.float32);d.vertices.foreach_get('co',P);P=P.reshape(-1,3);d.calc_loop_triangles();T=np.empty(len(d.loop_triangles)*3,np.int32);d.loop_triangles.foreach_get('vertices',T);T=T.reshape(-1,3)
        cr=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]);plat=o.name=='cloisons'
        if plat:P=P[T.ravel()];N=np.repeat(cr,3,0);K=np.repeat(OMB[o.name][T.ravel()],1);T=np.arange(len(T)*3).reshape(-1,3);n=len(P)
        else:
            N=np.zeros_like(P);[np.add.at(N,T[:,i],cr) for i in range(3)];K=OMB.get(o.name,np.ones(n))
        N/=np.maximum(np.linalg.norm(N,axis=1),1e-9)[:,None];U=np.zeros((n,2),np.float32)
        if d.uv_layers:
            i=np.empty(len(d.loops),np.int32);d.loops.foreach_get('vertex_index',i);u=np.empty(len(d.loops)*2,np.float32);d.uv_layers[0].data.foreach_get('uv',u);U[i]=u.reshape(-1,2)
        PP.append(P);NN.append(N);UU.append(U);CC.append(K);TT.append(T+b);b+=n
    jeu=lambda a:np.stack([a[:,0],a[:,2],-a[:,1]],1).astype(np.float32)
    e={'m':nom,'n':b,'t':sum(map(len,TT)),'p':pose(jeu(np.concatenate(PP))),'no':pose(jeu(np.concatenate(NN)))}
    if nom in('bol','rotor'):e['uv']=pose(np.concatenate(UU))
    else:e['c']=pose(np.round(np.clip(np.concatenate(CC),0,1)*255).astype(np.uint8))
    e['i']=pose(np.concatenate(TT).astype(np.uint16));ent['pieces'].append(e);print(nom,b,'sommets',e['t'],'triangles')
piece('bol',[bol]);piece('rotor',[rotor]);piece('fixe',[Ofixe]);piece('tourne',[Oaxe,Obras,Oann,Oclo])
h=json.dumps(ent,separators=(',',':')).encode();h+=b' '*(-len(h)%4);open(os.path.join(SORTIE,'roue.bin'),'wb').write(struct.pack('<I',len(h))+h+blob);print('roue.bin',(len(h)+len(blob))//1000,'Ko',round(time.time()-T0,1),'s')
