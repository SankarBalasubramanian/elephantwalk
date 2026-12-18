import re, numpy as np, trimesh
from shapely.geometry import LineString, Point, Polygon, MultiPolygon, box
from shapely.ops import unary_union
from shapely import affinity
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties

PATHS=["M10 40C10 27 19 20 31 20C38 20 43 22 46 25C50 23 55 25 57 30C58 33 58 36 57 39C57 44 58 48 60 50C61 51 61 53 59 53",
"M10 40L12.5 54","M17 46L18 54","M17 46C25 48 34 48 40 46","M40 46L42 54","M51 40L51.5 54",
"M52 40C54 42 56 42 57.5 40.5","M45 26C40 28 40 37 46 39C49 37 49 31 47 27","M10 34C7 35 6 38 7 41","M4 57H24","M30 57H62"]
def parse(d):
    toks=re.findall(r'[MCLH]|-?\d*\.?\d+',d); pts=[];i=0;cmd=None;cur=None
    while i<len(toks):
        t=toks[i]
        if t in 'MCLH': cmd=t;i+=1;continue
        if cmd=='M': cur=(float(toks[i]),float(toks[i+1]));pts.append(cur);i+=2;cmd='L'
        elif cmd=='L': cur=(float(toks[i]),float(toks[i+1]));pts.append(cur);i+=2
        elif cmd=='H': cur=(float(toks[i]),cur[1]);pts.append(cur);i+=1
        elif cmd=='C':
            p1=(float(toks[i]),float(toks[i+1]));p2=(float(toks[i+2]),float(toks[i+3]));p3=(float(toks[i+4]),float(toks[i+5]));i+=6
            p0=cur
            for s in np.linspace(0,1,25)[1:]:
                pts.append(tuple((1-s)**3*np.array(p0)+3*(1-s)**2*s*np.array(p1)+3*(1-s)*s**2*np.array(p2)+s**3*np.array(p3)))
            cur=p3
    return pts
def elephant(stroke=2.2):
    geoms=[LineString(parse(d)).buffer(stroke/2,quad_segs=12) for d in PATHS]
    geoms.append(Point(51,30.5).buffer(1.6,quad_segs=12))
    g=unary_union(geoms)
    return affinity.scale(g,1,-1,origin=(0,0))  # flip y (SVG down) to CAD up
def fit(g,cx,cy,width):
    minx,miny,maxx,maxy=g.bounds; s=width/(maxx-minx)
    g=affinity.scale(g,s,s,origin=(minx,miny))
    minx,miny,maxx,maxy=g.bounds
    return affinity.translate(g,cx-(minx+maxx)/2,cy-(miny+maxy)/2)
def extrude(g,h,z0=0):
    polys=[g] if isinstance(g,Polygon) else list(g.geoms)
    ms=[trimesh.creation.extrude_polygon(p,h) for p in polys]
    m=trimesh.util.concatenate(ms); m.apply_translation([0,0,z0]); return m
def text_poly(s,font,size,thicken=0.12):
    tp=TextPath((0,0),s,size=size,prop=FontProperties(fname=font))
    polys=[]
    for poly in tp.to_polygons():
        if len(poly)>=3: polys.append(Polygon(poly))
    # even-odd: build by xor
    res=Polygon()
    for p in polys:
        p=p.buffer(0); res=res.symmetric_difference(p)
    return res.buffer(thicken,quad_segs=8)

BASE=3.6; RELIEF=1.2; MAG_D=10.4; MAG_H=2.2
def make(name,outline,art,magnets):
    base=extrude(outline,BASE)
    import manifold3d
    for (x,y) in magnets:
        cyl=trimesh.creation.cylinder(radius=MAG_D/2,height=MAG_H*2,sections=64); cyl.apply_translation([x,y,0])
        base=base.difference(cyl)
    top=extrude(art.intersection(outline.buffer(-1.0)),RELIEF,BASE)
    base.export(f'{name}-base.stl'); top.export(f'{name}-logo.stl')
    both=trimesh.util.concatenate([base,top]); both.export(f'{name}-single-colour.stl')
    sc=trimesh.Scene(); sc.add_geometry(base,node_name='base (red)'); sc.add_geometry(top,node_name='logo (white)')
    sc.export(f'{name}-two-colour.3mf')
    print(name,'size mm',np.round(both.extents,1),'watertight',base.is_watertight,top.is_watertight)
    return base,top

# 1. Round badge, 50 mm
D=50
circle=Point(0,0).buffer(D/2,quad_segs=64)
ring=circle.buffer(-1.6).difference(circle.buffer(-3.0))   # thin raised rim
el=fit(elephant(),0,1,36)
art1=unary_union([el,ring])
b1,t1=make('Elephant-Walk-magnet-round',circle,art1,[(0,0)])

# 2. Name plate 80 x 28 mm
W,H=80,28
plate=box(-W/2,-H/2,W/2,H/2).buffer(0).buffer(-4).buffer(4,quad_segs=16)
el2=fit(elephant(2.6),-W/2+15,0,22)
txt=text_poly('Elephant Walk','/root/.fonts/InstrumentSerif-Regular.ttf',11)
minx,miny,maxx,maxy=txt.bounds
avail=W-30-6; s=min(1,avail/(maxx-minx)); txt=affinity.scale(txt,s,s,origin=(minx,miny))
minx,miny,maxx,maxy=txt.bounds; txt=affinity.translate(txt,-W/2+29-minx,-(miny+maxy)/2)
rim2=plate.buffer(-1.4).difference(plate.buffer(-2.6))
art2=unary_union([el2,txt,rim2])
b2,t2=make('Elephant-Walk-magnet-nameplate',plate,art2,[(-20,0),(20,0)])

# previews
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,ax=plt.subplots(1,2,figsize=(12,4.2))
for a,(o,art,mags,title) in zip(ax,[(circle,art1,[(0,0)],'Round badge  Ø50 mm'),(plate,art2,[(-20,0),(20,0)],'Name plate  80 × 28 mm')]):
    for g,c in [(o,'#9E2B25'),(art.intersection(o.buffer(-1)),'#FAFAF7')]:
        for p in ([g] if isinstance(g,Polygon) else g.geoms):
            x,y=p.exterior.xy; a.fill(x,y,color=c,lw=0)
            for h in p.interiors: x,y=h.xy; a.fill(x,y,color='#9E2B25' if c=='#FAFAF7' else 'white',lw=0)
    for (mx,my) in mags: a.add_patch(plt.Circle((mx,my),MAG_D/2,fill=False,ls='--',color='#333',lw=1))
    a.set_aspect('equal'); a.axis('off'); a.set_title(title+'   (dashed = magnet pocket on back)',fontsize=10)
plt.tight_layout(); plt.savefig('Elephant-Walk-magnet-preview.png',dpi=160)
