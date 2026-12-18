import trimesh, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
fig,axs=plt.subplots(2,2,figsize=(12,7.5),gridspec_kw={'width_ratios':[50,80]})
for col,(n,title) in enumerate([('round','Round badge  Ø50 mm'),('nameplate','Name plate  80 × 28 mm')]):
    b=trimesh.load(f'Elephant-Walk-magnet-{n}-base.stl'); t=trimesh.load(f'Elephant-Walk-magnet-{n}-logo.stl')
    # front: top faces
    ax=axs[0,col]
    for m,c in [(b,'#9E2B25'),(t,'#FAFAF7')]:
        f=m.faces[m.face_normals[:,2]>0.9]; ax.add_collection(PolyCollection(m.vertices[f][:,:,:2],facecolor=c,edgecolor=c,lw=0.2))
    ax.autoscale(); ax.set_aspect('equal'); ax.axis('off'); ax.set_title(title+' — front',fontsize=10)
    # back: bottom faces (mirrored view)
    ax=axs[1,col]
    f=b.faces[b.face_normals[:,2]<-0.9]; v=b.vertices[f]
    ax.add_collection(PolyCollection(np.stack([-v[:,:,0],v[:,:,1]],-1),facecolor='#7A1F1A',edgecolor='#7A1F1A',lw=0.2,zorder=1))
    ax.autoscale(); ax.set_aspect('equal'); ax.axis('off'); ax.set_title('back',fontsize=10)
plt.tight_layout(); plt.savefig('Elephant-Walk-magnet-preview.png',dpi=150)
