# Autour de roue.py (Blender n'a pas de quoi écrire du texte ni du WebP) : "avant" dessine les numéros, "apres" range les images dans ../modeles
import sys,re,math,os
import numpy as np
from PIL import Image,ImageDraw,ImageFont
ICI=os.path.dirname(os.path.abspath(__file__));T=os.path.join(ICI,'..','tvsrc');S=os.path.join(ICI,'..','..','modeles');src=open(os.path.join(ICI,'roue.py'),encoding='utf-8').read()
if sys.argv[1]=='avant':
    exec(re.search(r'^PR=.*$',src,re.M)[0]);ORDRE=eval(re.search(r'^ORDRE=(\[.*?\])',src,re.M)[1]);W,H=4096,512;long=np.hypot(*np.diff(PR,axis=0).T).sum();PAS=2*math.pi/37
    img=Image.new('L',(W,H),0);ft=ImageFont.truetype(os.path.join(T,'yeseva.ttf'),220);ux=W/(2*math.pi*1.765);uy=H/long;y0=(1.935-1.765)*uy
    for i,nb in enumerate(ORDRE):
        g=Image.new('L',(420,300),0);ImageDraw.Draw(g).text((210,150),str(nb),255,font=ft,anchor='mm');b=g.getbbox();g=g.crop(b);hh=.205*uy;ww=min((b[2]-b[0])/(b[3]-b[1])*.205*ux,.262*ux);g=g.resize((max(1,round(ww)),round(hh)),Image.LANCZOS);x=round(i*PAS/(2*math.pi)*W-ww/2);y=round(y0-hh/2)
        for dx in(0,W,-W):img.paste(g,(x+dx,y),g)
    np.save(os.path.join(T,'chiffres.npy'),np.asarray(img))
else:
    for n,q in(('roue-bol',86),('roue-rotor',90),('roue-lumiere',90),('table',90),('or',92),('bille',92)):
        a=np.load(os.path.join(T,n+'.npy'));im=Image.fromarray(a[::-1] if n in('or','bille') else a);im.save(os.path.join(S,n+'.webp'),quality=q,method=6);print(n,im.size,os.path.getsize(os.path.join(S,n+'.webp'))//1000,'Ko')
