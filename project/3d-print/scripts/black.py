exec(open('build.py').read().split('BASE=3.6')[0])
import trimesh, numpy as np
from shapely.geometry import LineString, Point, box
from shapely.ops import unary_union
from shapely import affinity
MAG_D=10.4; MAG_H=2.2
def pockets(m,pts):
    for (x,y) in pts:
        c=trimesh.creation.cylinder(radius=MAG_D/2,height=MAG_H*2,sections=64); c.apply_translation([x,y,0]); m=m.difference(c)
    return m
def report(n,m): print(n,np.round(m.extents,1),'watertight',m.is_watertight,'vol',round(m.volume))

# ---------- 1. Cut-out silhouette, Ø50 ----------
R=25; T=3.6
# elephant with legs/trunk extended to the ground; eye bridged to ear
extra=["M12.5 54L13 57","M18 54L18.2 57","M42 54L42.4 57","M51.5 54L51.6 57","M59 53L60.5 57","M51 30.5L48.8 31.5"]
geoms=[LineString(parse(d)).buffer(1.6,quad_segs=12) for d in PATHS if not d.startswith('M4 57') and not d.startswith('M30 57')]
geoms+= [LineString(parse(d)).buffer(1.6,quad_segs=12) for d in extra]
geoms.append(Point(51,30.5).buffer(1.8,quad_segs=12))
el=affinity.scale(unary_union(geoms),1,-1,origin=(0,0))
el=fit(el,0,0,1); minx,miny,maxx,maxy=el.bounds
# scale so elephant is 34 mm wide and its feet sit on ground line y=-8
el=fit(unary_union(geoms),0,0,34); el=affinity.scale(el,1,-1,origin=(0,0)) if False else el
el=affinity.scale(unary_union(geoms),1,-1,origin=(0,0)); minx,miny,maxx,maxy=el.bounds; s=34/(maxx-minx)
el=affinity.scale(el,s,s,origin=(minx,miny)); minx,miny,maxx,maxy=el.bounds
GROUND=-9.0
el=affinity.translate(el,-(minx+maxx)/2,GROUND-miny-0.6)
disc=Point(0,0).buffer(R,quad_segs=96)
ring=disc.difference(disc.buffer(-3.0))
hill=disc.intersection(box(-R,-R,R,GROUND))          # solid ground segment holds the magnets
shape=unary_union([ring,hill,el.intersection(disc)])
print('silhouette pieces:',shape.geom_type,len(getattr(shape,'geoms',[1])))
m=extrude(shape,T); m=pockets(m,[(-9,-16.5),(9,-16.5)])
m.export('black/EW-1-cutout-silhouette.stl'); report('cutout',m)
SIL=shape

# ---------- 2. Engraved badges (paint-fill) ----------
DEPTH=1.0; T2=4.0
def engraved(name,outline,art,mags):
    m=extrude(outline,T2); m=pockets(m,mags)
    cut=extrude(art.intersection(outline.buffer(-1.2)),DEPTH+1,T2-DEPTH)
    m=m.difference(cut); m.export(f'black/{name}.stl'); report(name,m); return m
# 2a name plate
W,H=80,28
plate=box(-W/2,-H/2,W/2,H/2).buffer(-4).buffer(4,quad_segs=16)
el2=fit(elephant(3.0),-W/2+15,0,22)
txt=text_poly('Elephant','/root/.fonts/InstrumentSerif-Regular.ttf',11,0.15)
tw=text_poly('Walk','/root/.fonts/InstrumentSerif-Italic.ttf',11,0.15)
bx=txt.bounds; tw=affinity.translate(tw,bx[2]+2.4-tw.bounds[0],0)
words=unary_union([txt,tw]); minx,miny,maxx,maxy=words.bounds
s=min(1,(W-36)/(maxx-minx)); words=affinity.scale(words,s,s,origin=(minx,miny))
minx,miny,maxx,maxy=words.bounds; words=affinity.translate(words,-W/2+29.5-minx,-(miny+maxy)/2)
rim=plate.buffer(-1.6).difference(plate.buffer(-2.6))
ART2=unary_union([el2,words,rim]); PLATE=plate
engraved('EW-2-engraved-nameplate',plate,ART2,[(-20,0),(20,0)])
# 2b round badge
circle=Point(0,0).buffer(25,quad_segs=96)
ART3=unary_union([fit(elephant(2.8),0,1,36),circle.buffer(-1.8).difference(circle.buffer(-3.0))])
engraved('EW-2-engraved-round',circle,ART3,[(0,0)])

# ---------- preview ----------
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import PathPatch
from matplotlib.path import Path
def patch(g,**kw):
    from shapely.geometry.polygon import orient
    verts=[];codes=[]
    for p in ([g] if g.geom_type=='Polygon' else g.geoms):
        p=orient(p)
        for ring_,rev in [(p.exterior,False)]+[(i,False) for i in p.interiors]:
            c=list(ring_.coords); verts+=c; codes+=[Path.MOVETO]+[Path.LINETO]*(len(c)-2)+[Path.CLOSEPOLY]
    return PathPatch(Path(verts,codes),**kw)
fig,ax=plt.subplots(1,3,figsize=(15,5.2),gridspec_kw={'width_ratios':[50,80,50]})
ax[0].add_patch(plt.Rectangle((-30,-30),60,60,color='#EDEDE8')); ax[0].add_patch(patch(SIL,color='#1a1a1a'))
for x in (-9,9): ax[0].add_patch(plt.Circle((x,-16.5),5.2,fill=False,ls='--',color='#777',lw=0.8))
ax[0].set_title('1 · Cut-out silhouette Ø50 mm\n(on a white fridge; dashed = magnets behind)',fontsize=10)
for a,o,art,t in [(ax[1],PLATE,ART2,'2 · Engraved name plate 80 × 28 mm\n(grooves filled with white paint marker)'),(ax[2],circle,ART3,'2 · Engraved round badge Ø50 mm\n(grooves filled with gold paint marker)')]:
    a.add_patch(patch(o,color='#1a1a1a')); a.add_patch(patch(art.intersection(o.buffer(-1.2)),color='#F2F0EA' if 'name' in t else '#C9A24A'))
    a.set_title(t,fontsize=10)
for a in ax: a.set_aspect('equal'); a.autoscale(); a.axis('off')
plt.tight_layout(); plt.savefig('black/EW-black-magnets-preview.png',dpi=150)
