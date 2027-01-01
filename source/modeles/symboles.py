# Les symboles du jeu (gorgée, verre, cases, losanges, plaques d'or), sculptés et peints, rendus sur fond transparent :
#   blender -b --factory-startup -P modeles/symboles.py            -> symboles/<nom>.png
import bpy,math,os,random
ICI=os.path.dirname(os.path.abspath(__file__));SORTIE=os.path.join(ICI,'..','symboles');os.makedirs(SORTIE,exist_ok=True)
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete()
S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.samples=128;S.cycles.use_denoising=True;S.render.film_transparent=True;S.view_settings.view_transform='Standard';S.render.image_settings.color_mode='RGBA'
def lin(h):return tuple((lambda c:c/12.92 if c<=.04045 else((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(0,2,4))+(1,)
def mat(nom,c,fonce,clair,metal=0,rug=.35,vernis=.6,usure=.6,ech=2.2):
    m=bpy.data.materials.new(nom);m.use_nodes=True;N,L=m.node_tree.nodes,m.node_tree.links;p=next(n for n in N if n.type=='BSDF_PRINCIPLED')
    tc=N.new('ShaderNodeTexCoord');b=N.new('ShaderNodeTexNoise');b.inputs['Scale'].default_value=ech;b.inputs['Detail'].default_value=5;b.inputs['Distortion'].default_value=1.2;L.new(tc.outputs['Object'],b.inputs['Vector'])
    r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.34;r.color_ramp.elements[0].color=lin(fonce);r.color_ramp.elements[1].position=.66;r.color_ramp.elements[1].color=lin(c);L.new(b.outputs['Fac'],r.inputs['Fac'])
    g=N.new('ShaderNodeNewGeometry');e=N.new('ShaderNodeValToRGB');e.color_ramp.elements[0].position=.5;e.color_ramp.elements[0].color=(0,0,0,1);e.color_ramp.elements[1].position=.6;e.color_ramp.elements[1].color=(usure,)*3+(1,);L.new(g.outputs['Pointiness'],e.inputs['Fac'])
    x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(e.outputs['Color'],x.inputs[0]);L.new(r.outputs['Color'],x.inputs[6]);x.inputs[7].default_value=lin(clair);L.new(x.outputs[2],p.inputs['Base Color'])
    b2=N.new('ShaderNodeMapRange');b2.inputs[3].default_value=rug*.7;b2.inputs[4].default_value=rug*1.4;L.new(b.outputs['Fac'],b2.inputs[0]);L.new(b2.outputs[0],p.inputs['Roughness'])
    bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.12;bp.inputs['Distance'].default_value=.05;L.new(b.outputs['Fac'],bp.inputs['Height']);L.new(bp.outputs[0],p.inputs['Normal'])
    p.inputs['Metallic'].default_value=metal;p.inputs['Specular IOR Level'].default_value=.5 if metal or vernis>.4 else .08;p.inputs['Coat Weight'].default_value=vernis;p.inputs['Coat Roughness'].default_value=.12;return m
OR=mat('or','ffc44d','d98a22','fff0b0',1,.38,.2,.9);ROUGE=mat('rouge','c40a1e','7d0414','ff6a5e',0,.3,.08);NOIR=mat('noir','120e11','060406','6f6168',0,.34,.02);VERT=mat('vert','08702f','034a1e','5fd08a',0,.3,.08);VERTF=mat('vertf','0a5a2d','063d1e','2f9a5c')
AMBRE=mat('ambre','ffae1c','d96c08','ffe08a',0,.18,1,.5,1.6);BIERE=mat('biere','f7a313','c9680a','ffd76a',0,.16,1,.9,2.4);VERRE=mat('verre','e8f0ea','b9cfca','ffffff',0,.12,1,.5);MOUSSE=mat('mousse','fffdf4','e9dcc0','ffffff',0,.6,.1,.3,3)
def ajoute(d,m,z=0):
    o=bpy.data.objects.new('o',d);d.materials.append(m);o.location.z=z;S.collection.objects.link(o);return o
def arrondi(pts,r,n=8):
    P=[];k=len(pts)
    for i in range(k):
        a,b,c=pts[i-1],pts[i],pts[(i+1)%k];u=lambda p,q:(lambda d:((q[0]-p[0])/d,(q[1]-p[1])/d))(math.hypot(q[0]-p[0],q[1]-p[1]));v,w=u(b,a),u(b,c)
        t=math.acos(max(-1,min(1,v[0]*w[0]+v[1]*w[1])))/2;l=r/math.tan(t);p,q=(b[0]+v[0]*l,b[1]+v[1]*l),(b[0]+w[0]*l,b[1]+w[1]*l)
        for j in range(n+1):
            s=j/n;P.append(((1-s)**2*p[0]+2*s*(1-s)*b[0]+s*s*q[0],(1-s)**2*p[1]+2*s*(1-s)*b[1]+s*s*q[1]))
    return P
def trace(P,m,plein,ep,bis,z=0):
    c=bpy.data.curves.new('c','CURVE');c.dimensions='2D' if plein else '3D';s=c.splines.new('POLY');s.points.add(len(P)-1);s.use_cyclic_u=True
    for q,(x,y) in zip(s.points,P):q.co=(x,y,0,1)
    if plein:c.fill_mode='BOTH';c.extrude=ep
    c.bevel_depth=bis;c.bevel_resolution=5;o=ajoute(c,m,z);bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.convert(target='MESH');o.select_set(False);return o
rect=lambda x,y,w,h:[(x-w/2,y-h/2),(x+w/2,y-h/2),(x+w/2,y+h/2),(x-w/2,y+h/2)]
def tour(prof,m,n=64,mod=lambda a,y:1,sub=1):
    V=[];F=[];k=len(prof)
    for i in range(n):
        a=2*math.pi*i/n
        for r,y in prof:q=r*mod(a,y);V.append((q*math.cos(a),y,q*math.sin(a)))
    for i in range(n):
        for j in range(k-1):F.append((i*k+j,i*k+j+1,((i+1)%n)*k+j+1,((i+1)%n)*k+j))
    d=bpy.data.meshes.new('t');d.from_pydata(V,[],F);d.update();o=ajoute(d,m)
    for p in d.polygons:p.use_smooth=True
    bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.remove_doubles(threshold=.0005);bpy.ops.mesh.normals_make_consistent();bpy.ops.object.mode_set(mode='OBJECT');o.select_set(False)
    if sub:s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=sub
    return o
def case(m):
    P=arrondi(rect(0,0,1.78,1.78),.34);trace(P,m,1,.06,.05);trace(P,OR,0,0,.085,.08)
def los(m):
    P=arrondi([(0,-.66),(.98,0),(0,.66),(-.98,0)],.07);trace(P,m,1,.08,.05);trace(P,OR,0,0,.075,.1)
def plaques(nx,ny):
    u=.56;[trace(arrondi(rect((i-(nx-1)/2)*u,(j-(ny-1)/2)*u,.36,.36),.07),OR,1,.06,.07) for i in range(nx) for j in range(ny)]
def rang(i):
    for k in range(3):trace(arrondi(rect(0,(1-k)*.58,1.62,.3),.1),OR if k==i else VERTF,1,.05 if k==i else .02,.07)
def goutte():
    P=[(0,1.02),(.05,.96),(.13,.8),(.26,.55),(.42,.28),(.56,.02),(.63,-.24),(.6,-.5),(.47,-.74),(.26,-.9),(0,-.95)];o=tour(P,AMBRE,48,sub=2);o.rotation_euler.z=-.14
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.1,location=(-.27,-.22,.56));b=bpy.context.object;b.scale=(.8,1.7,.5);b.rotation_euler.z=-.25;b.data.materials.append(MOUSSE);bpy.ops.object.shade_smooth()
def chope():
    random.seed(4);cote=lambda a,y:1+.045*abs(math.cos(a*5)) if -.72<y<.42 else 1
    tour([(0,-.95),(.5,-.95),(.62,-.9),(.64,-.8),(.6,-.72)],VERRE);tour([(.58,-.74),(.6,-.66),(.6,-.2),(.6,.3),(.6,.42),(.62,.5)],BIERE,80,cote);tour([(.6,.4),(.66,.45),(.66,.55),(.6,.6),(0,.6)],VERRE)
    c=bpy.data.curves.new('a','CURVE');c.dimensions='3D';s=c.splines.new('BEZIER');s.bezier_points.add(2)
    for q,(x,y) in zip(s.bezier_points,[(.56,.26),(1.06,-.14),(.56,-.56)]):q.co=(x,y,.05);q.handle_left_type=q.handle_right_type='AUTO'
    c.bevel_depth=.115;c.bevel_resolution=6;ajoute(c,VERRE)
    mb=bpy.data.metaballs.new('m');mb.resolution=mb.render_resolution=.05;o=ajoute(mb,MOUSSE)
    for x,y,z,r in[(0,.68,.1,.62),(-.42,.68,.2,.46),(.42,.7,.18,.46),(-.2,.92,.25,.42),(.22,.95,.2,.44),(0,.7,.5,.42),(-.36,.45,.5,.3),(-.38,.24,.55,.22),(.3,.52,.55,.28),(-.55,.72,0,.34),(.55,.72,0,.34)]:e=mb.elements.new();e.co=(x,y,z);e.radius=r
def lampe(loc,e,t,c=(1,1,1)):
    d=bpy.data.lights.new('l','AREA');d.energy=e;d.size=t;d.color=c;o=bpy.data.objects.new('l',d);o.location=loc;S.collection.objects.link(o);import mathutils;o.rotation_euler=(mathutils.Vector((0,0,0))-mathutils.Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
GARDE=[lampe((-2.4,3.2,3.4),190,1.6,(1,.93,.82)),lampe((3.2,.4,2.6),55,2,(1,.8,.6)),lampe((0,-3,2.2),35,2.6,(.75,.85,1)),lampe((.4,3.4,-1.4),60,1.5)]
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;N,L=w.node_tree.nodes,w.node_tree.links;tc=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');r=N.new('ShaderNodeValToRGB');L.new(tc.outputs['Generated'],sp.inputs[0]);mr=N.new('ShaderNodeMapRange');mr.inputs[1].default_value=-1;L.new(sp.outputs[1],mr.inputs[0]);L.new(mr.outputs[0],r.inputs[0])
E=r.color_ramp.elements;E[0].color=(.05,.03,.02,1);E[1].color=(1,.9,.72,1);a=E.new(.5);a.color=(.46,.34,.22,1);a=E.new(.62);a.color=(.9,.72,.5,1);L.new(r.outputs[0],next(n for n in N if n.type=='BACKGROUND').inputs[0])
cd=bpy.data.cameras.new('c');cd.type='ORTHO';cam=bpy.data.objects.new('c',cd);S.collection.objects.link(cam);S.camera=cam
T={'caser':(case,(ROUGE,),2,2),'casen':(case,(NOIR,),2,2),'caseg':(case,(VERT,),2,2),'losr':(los,(ROUGE,),2.2,1.52),'losn':(los,(NOIR,),2.2,1.52),'p1':(plaques,(1,1),.58,.58),'p2':(plaques,(2,1),1.14,.58),'p3':(plaques,(1,3),.58,1.7),'p4':(plaques,(2,2),1.14,1.14),'p6':(plaques,(2,3),1.14,1.7),
 'rang0':(rang,(0,),1.9,1.66),'rang1':(rang,(1,),1.9,1.66),'rang2':(rang,(2,),1.9,1.66),'goutte':(goutte,(),1.5,2.1),'chope':(chope,(),2.1,2.2)}
for nom,(f,a,lx,ly) in T.items():
    for o in list(S.objects):
        if o not in GARDE and o is not cam:bpy.data.objects.remove(o,do_unlink=True)
    f(*a);rond=nom in('goutte','chope');e=.3 if rond else 0;cx=.17 if nom=='chope' else 0;cy=.06 if nom=='chope' else .03 if nom=='goutte' else 0
    cam.location=(cx,cy+6*math.sin(e),6*math.cos(e));cam.rotation_euler=(-e,0,0);cd.ortho_scale=max(lx,ly)
    k=128/2 if not nom[0]=='p' else 110/1.14;S.render.resolution_x,S.render.resolution_y=round(lx*k*(1 if not rond else .95)),round(ly*k*(1 if not rond else .95));S.render.filepath=os.path.join(SORTIE,nom+'.png');bpy.ops.render.render(write_still=True)
print('symboles faits',len(T))
