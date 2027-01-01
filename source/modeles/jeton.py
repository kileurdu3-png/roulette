# Le jeton, sculpté et peint, vu de dessus : rendu une fois avec un corps blanc et une fois avec un corps noir, le jeu en tire toutes les couleurs
#   blender -b --factory-startup -P modeles/jeton.py      -> symboles/jeton-blanc.png, symboles/jeton-noir.png
import bpy,math,os
from mathutils import Vector
ICI=os.path.dirname(os.path.abspath(__file__));SORTIE=os.path.join(ICI,'..','symboles')
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete();S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.samples=256;S.render.film_transparent=True;S.view_settings.view_transform='Standard'
lin=lambda h:tuple((lambda c:c/12.92 if c<=.04045 else((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(0,2,4))+(1,)
def mat(nom,c,rug=.4,metal=0,spec=.3,use=.06):
    m=bpy.data.materials.new(nom);m.use_nodes=True;N,L=m.node_tree.nodes,m.node_tree.links;p=next(n for n in N if n.type=='BSDF_PRINCIPLED');p.inputs['Roughness'].default_value=rug;p.inputs['Metallic'].default_value=metal;p.inputs['Specular IOR Level'].default_value=spec
    t=N.new('ShaderNodeTexCoord');b=N.new('ShaderNodeTexNoise');b.inputs['Scale'].default_value=3.2;b.inputs['Detail'].default_value=6;b.inputs['Distortion'].default_value=1.5;L.new(t.outputs['Object'],b.inputs['Vector']);r=N.new('ShaderNodeValToRGB');E=r.color_ramp.elements;E[0].position=.32;E[1].position=.68;q=lin(c);E[0].color=tuple(x*(1-use*5) for x in q[:3])+(1,);E[1].color=q;L.new(b.outputs['Fac'],r.inputs[0]);L.new(r.outputs[0],p.inputs['Base Color'])
    u=N.new('ShaderNodeBump');u.inputs['Strength'].default_value=.1;u.inputs['Distance'].default_value=.03;L.new(b.outputs['Fac'],u.inputs['Height']);L.new(u.outputs[0],p.inputs['Normal']);return m
def tour(P,m,n=128,sect=None):
    V=[];F=[];k=len(P);A=[2*math.pi*i/n for i in range(n)] if not sect else [sect[0]+(sect[1]-sect[0])*i/n for i in range(n+1)];q=len(A)
    for a in A:
        for r,z in P:V.append((r*math.cos(a),r*math.sin(a),z))
    for i in range(n):
        for j in range(k-1):F.append((i*k+j,((i+1)%q)*k+j,((i+1)%q)*k+j+1,i*k+j+1))
    d=bpy.data.meshes.new('j');d.from_pydata(V,[],F);d.validate();o=bpy.data.objects.new('j',d);S.collection.objects.link(o);d.materials.append(m)
    for p in d.polygons:p.use_smooth=True
    bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent();bpy.ops.object.mode_set(mode='OBJECT');o.select_set(False);return o
CREME=mat('creme','fbf1da',.42,0,.3,.05);OR=mat('or','f6bb4a',.32,1,.5,.05)
bord=[(1.0,-.1),(1.0,.04),(.985,.09),(.955,.125),(.9,.14),(.79,.14),(.765,.125),(.755,.09)];fond=[(.77,.06),(.72,.06),(.6,.075),(.3,.1),(0,.105)]
corps=[tour(bord,None) if False else tour(bord,CREME),tour(fond,CREME)]
for i in range(8):
    a=i*math.pi/4;h=.018;P=[(1.012,-.1),(1.012,.045),(.995,.1),(.962,.125+h),(.9,.14+h),(.8,.14+h),(.775,.14)];tour(P,CREME,12,(a-.17,a+.17))
    b=a+math.pi/8;bpy.ops.mesh.primitive_uv_sphere_add(radius=.034,location=(.878*math.cos(b),.878*math.sin(b),.14));o=bpy.context.object;o.scale.z=.6;o.data.materials.append(OR);bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_torus_add(major_radius=.735,minor_radius=.032,major_segments=128,minor_segments=16,location=(0,0,.085));bpy.context.object.data.materials.append(OR);bpy.ops.object.shade_smooth()
def lampe(x,y,z,t,e,c):
    d=bpy.data.lights.new('l','AREA');d.size=t;d.energy=e;d.color=c;o=bpy.data.objects.new('l',d);o.location=(x,y,z);o.rotation_euler=(-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o)
lampe(-2.6,3.2,3.2,1.2,210,(1,.94,.84));lampe(3,-1.5,3,2.5,45,(1,.85,.7));lampe(0,0,6,5,60,(1,1,1))
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;next(n for n in w.node_tree.nodes if n.type=='BACKGROUND').inputs[0].default_value=(.34,.3,.25,1)
cd=bpy.data.cameras.new('c');cd.type='ORTHO';cd.ortho_scale=2.03;c=bpy.data.objects.new('c',cd);c.location=(0,0,5);S.collection.objects.link(c);S.camera=c;S.render.resolution_x=S.render.resolution_y=256
for nom,h,u in(('jeton-blanc','ffffff',.05),('jeton-noir','000000',0)):
    m=mat(nom,h,.4,0,.06,u)
    for o in corps:o.data.materials.clear();o.data.materials.append(m)
    S.render.filepath=os.path.join(SORTIE,nom+'.png');bpy.ops.render.render(write_still=True)
print('jeton fait')
