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
m=extrude(shape,T); m.export('keychain/EW-keychain-A.stl'); print('watertight',m.is_watertight,'vol',round(m.volume))
# plate of 10: 5 x 2 on the P2S bed (256 x 256)
w=shape.bounds[2]-shape.bounds[0]; h=shape.bounds[3]-shape.bounds[1]; gap=6
parts=[]
for r in range(2):
    for c in range(5):
        p=m.copy(); p.apply_translation([(c-2)*(w+gap),(r-0.5)*(h+gap),0]); parts.append(p)
plate=trimesh.util.concatenate(parts); plate.apply_translation([128,128,0])
plate.export('keychain/EW-keychain-A-plate-of-10.stl'); print('plate extents',np.round(plate.extents,1))
sc=trimesh.Scene(); [sc.add_geometry(p.copy(),node_name=f'keychain {i+1}') for i,p in enumerate(parts)]
sc.export('keychain/EW-keychain-A-plate-of-10.3mf')
# STEP
exec(open('step.py').read().split("os.makedirs('step'")[0])
s=prisms(shape,T); save([s],'EW-keychain-A'); os.replace('step/EW-keychain-A.step','keychain/EW-keychain-A.step')
# preview
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
fig,ax=plt.subplots(1,2,figsize=(13,5.6),gridspec_kw={'width_ratios':[1,2.2]})
ax[0].add_patch(plt.Rectangle((-30,-28),60,62,color='#EDEDE8')); ax[0].add_patch(patch(shape,color='#1c1c1c'))
ax[0].set_title(f'A with keychain loop\n40 mm circle · {h:.0f} mm tall with loop · 2 mm thick · Ø4.5 mm hole',fontsize=10)
f=plate.faces[plate.face_normals[:,2]>0.9]; ax[1].add_patch(plt.Rectangle((0,0),256,256,color='#2b2b2b'))
ax[1].add_collection(PolyCollection(plate.vertices[f][:,:,:2],facecolor='#d9d9d4',edgecolor='#d9d9d4',lw=0.1))
ax[1].set_xlim(0,256); ax[1].set_ylim(0,256); ax[1].set_title('Plate of 10 on the P2S bed (256 × 256 mm)',fontsize=10)
for a in ax: a.set_aspect('equal'); a.axis('off')
ax[0].autoscale()
plt.tight_layout(); plt.savefig('keychain/EW-keychain-A-preview.png',dpi=140)
