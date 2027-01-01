# petits plans du tapis pour le rappel des multiplicateurs : des cases, et le jeton posé là où il faut.
# Assemblés avec les cases et le jeton déjà sculptés dans Blender :  python modeles/mises.py
from PIL import Image,ImageChops
import numpy as np
S='symboles/';C=128;P=C-13                                     # les cadres dorés de deux cases voisines se confondent
case={c:Image.open(S+f'case{c}.png').convert('RGBA') for c in'rn'}
a,b=(np.asarray(Image.open(S+f'jeton-{n}.png').convert('RGBA'),np.float32)/255 for n in('blanc','noir'))
j=np.clip(np.clip(a[...,:3]-b[...,:3],0,1)*np.array([.18,.48,.95])+b[...,:3],0,1);y,x=np.mgrid[:256,:256];m=np.clip(127-np.hypot(x-127.5,y-127.5),0,1)
jeton=Image.fromarray((np.dstack([j,m])*255).astype(np.uint8),'RGBA')
def plan(nom,grille,jx,jy,d=.62):
    l,h=len(grille[0]),len(grille);M=60;im=Image.new('RGBA',(P*(l-1)+C+2*M,P*(h-1)+C+2*M))
    for i,r in enumerate(grille):
        for k,c in enumerate(r):im.alpha_composite(case[c],(M+k*P,M+i*P))
    t=int(C*d);q=jeton.resize((t,t),Image.LANCZOS);X,Y=int(M+6+jx*P-t/2),int(M+6+jy*P-t/2)
    o=Image.new('RGBA',im.size);o.paste((0,0,0,150),(X+5,Y+8),q.getchannel('A'));im.alpha_composite(o);im.alpha_composite(q,(X,Y));im=im.crop(im.getbbox());im.save(S+nom+'.png');print(nom,im.size)
plan('m1',['r'],.5,.5,.7)
plan('m2',['rn'],1,.5,.7)
plan('m3',['r','n','r'],.5,3,.8)
plan('m4',['rn','nr'],1,1,.8)
plan('m6',['rn','nr','rn'],1,3,.8)
