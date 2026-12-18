exec(open('sticker.py').read().split("designs={}")[0])
import trimesh, numpy as np, os
from shapely.geometry import Point, box
from shapely.ops import unary_union
D=20; R=10; disc=Point(0,0).buffer(R,quad_segs=96)
RING=1.5
el=place(connected_elephant(2.3,False),0,0.6,14.2)
gy=el.bounds[1]+0.5
groundbar=disc.intersection(box(-R,gy-0.55,R,gy+0.55))
ring=disc.difference(disc.buffer(-RING))
# keychain loop on top: Ø11 tab with Ø4.5 hole, blended into the ring
tabc=(0,R+2.4)
tab=unary_union([Point(*tabc).buffer(3.6,quad_segs=48), box(-2.8,R-2,2.8,R+2.4)]).buffer(0.8).buffer(-0.8)
hole=Point(*tabc).buffer(1.6,quad_segs=48)
shape=unary_union([ring,el.intersection(disc),groundbar,tab.difference(disc.buffer(-RING))]).difference(hole)
thin=shape.difference(shape.buffer(-0.4).buffer(0.4)); print('areas narrower than 0.8 mm (mm2):',round(thin.area,2),'of',round(shape.area,1)); print('pieces',shape.geom_type, 'bounds',[round(b,1) for b in shape.bounds])
os.makedirs('keychain20',exist_ok=True)
exec(open('step.py').read().split("os.makedirs('step'")[0])
plain=unary_union([ring,el.intersection(disc),groundbar])
variants=[('EW-sticker-A-20mm',plain,1.5),('EW-keychain-A-20mm',shape,2.0)]
plates={}
for name,g,t in variants:
    m=extrude(g,t); m.export(f'keychain20/{name}.stl')
    w=g.bounds[2]-g.bounds[0]; h=g.bounds[3]-g.bounds[1]; gap=6
    parts=[]
    gap=4
    for c in range(10):
        p=m.copy(); p.apply_translation([(c-4.5)*(w+gap),0,0]); parts.append(p)
    pl=trimesh.util.concatenate(parts); pl.apply_translation([128,128,0]); pl.export(f'keychain20/{name}-plate-of-10.stl')
    sc=trimesh.Scene(); [sc.add_geometry(p,node_name=f'{name} {i+1}') for i,p in enumerate(parts)]; sc.export(f'keychain20/{name}-plate-of-10.3mf')
    save([prisms(g,t)],name); os.replace(f'step/{name}.step',f'keychain20/{name}.step')
    print(name,'watertight',m.is_watertight,'vol',round(m.volume),'size',np.round(m.extents,1),'plate',np.round(pl.extents,1))
    plates[name]=(g,t,h,pl)
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt

from matplotlib.path import Path
from matplotlib.patches import PathPatch
from shapely.geometry.polygon import orient
def patch(g,**kw):
    v=[];c=[]
    for p in ([g] if g.geom_type=='Polygon' else g.geoms):
        p=orient(p)
        for r in [p.exterior]+list(p.interiors):
            cc=list(r.coords); v+=cc; c+=[Path.MOVETO]+[Path.LINETO]*(len(cc)-2)+[Path.CLOSEPOLY]
    return PathPatch(Path(v,c),**kw)

fig,ax=plt.subplots(1,2,figsize=(11,6))
for a,(name,(g,t,h,pl)) in zip(ax,plates.items()):
    a.add_patch(plt.Rectangle((-14,-13.5),28,30,color='#EDEDE8')); a.add_patch(patch(g,color='#1c1c1c'))
    lab='Sticker (no loop)' if 'sticker' in name else 'Keychain (with loop)'
    a.set_title(f'{lab}\n20 mm circle · {h:.0f} mm tall · {t} mm thick'+(' · Ø3.2 mm hole' if 'key' in name else ''),fontsize=10)
    a.set_aspect('equal'); a.axis('off'); a.autoscale()
plt.tight_layout(); plt.savefig('keychain20/EW-A-options-preview.png',dpi=140)
