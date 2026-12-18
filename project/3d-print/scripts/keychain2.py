exec(open('sticker.py').read().split("designs={}")[0])
import trimesh, numpy as np, os
from shapely.geometry import Point, box
from shapely.ops import unary_union
T=2.0                     # thicker than the sticker so the loop is strong
RING=2.8
el=place(connected_elephant(1.75,False),0,1.2,28.5)
gy=el.bounds[1]+0.9
groundbar=disc.intersection(box(-R,gy-1.1,R,gy+1.1))
ring=disc.difference(disc.buffer(-RING))
# keychain loop on top: Ø11 tab with Ø4.5 hole, blended into the ring
tabc=(0,R+3.2)
tab=unary_union([Point(*tabc).buffer(5.5,quad_segs=48), box(-4.2,R-3,4.2,R+3.2)]).buffer(1.2).buffer(-1.2)
hole=Point(*tabc).buffer(2.25,quad_segs=48)
shape=unary_union([ring,el.intersection(disc),groundbar,tab.difference(disc.buffer(-RING))]).difference(hole)
print('pieces',shape.geom_type, 'bounds',[round(b,1) for b in shape.bounds])
os.makedirs('keychain',exist_ok=True)
exec(open('step.py').read().split("os.makedirs('step'")[0])
plain=unary_union([ring,el.intersection(disc),groundbar])
variants=[('EW-sticker-A',plain,1.5),('EW-keychain-A',shape,2.0)]
plates={}
for name,g,t in variants:
    m=extrude(g,t); m.export(f'keychain/{name}.stl')
    w=g.bounds[2]-g.bounds[0]; h=g.bounds[3]-g.bounds[1]; gap=6
    parts=[]
    for r in range(2):
        for c in range(5):
            p=m.copy(); p.apply_translation([(c-2)*(w+gap),(r-0.5)*(h+gap),0]); parts.append(p)
    pl=trimesh.util.concatenate(parts); pl.apply_translation([128,128,0]); pl.export(f'keychain/{name}-plate-of-10.stl')
    sc=trimesh.Scene(); [sc.add_geometry(p,node_name=f'{name} {i+1}') for i,p in enumerate(parts)]; sc.export(f'keychain/{name}-plate-of-10.3mf')
    save([prisms(g,t)],name); os.replace(f'step/{name}.step',f'keychain/{name}.step')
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
    a.add_patch(plt.Rectangle((-28,-27),56,60,color='#EDEDE8')); a.add_patch(patch(g,color='#1c1c1c'))
    lab='Sticker (no loop)' if 'sticker' in name else 'Keychain (with loop)'
    a.set_title(f'{lab}\n40 mm circle · {h:.0f} mm tall · {t} mm thick'+(' · Ø4.5 mm hole' if 'key' in name else ''),fontsize=10)
    a.set_aspect('equal'); a.axis('off'); a.autoscale()
plt.tight_layout(); plt.savefig('keychain/EW-A-options-preview.png',dpi=140)
