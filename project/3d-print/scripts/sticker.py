exec(open('build.py').read().split('BASE=3.6')[0])
from shapely.geometry import LineString, Point, box
from shapely.ops import unary_union
from shapely import affinity
import numpy as np
EXTRA=["M12.5 54L13 57","M18 54L18.2 57","M42 54L42.4 57","M51.5 54L51.6 57","M59 53L60.5 57","M51 30.5L48.8 31.5"]
def connected_elephant(w=1.6, ground=True):
    g=[LineString(parse(d)).buffer(w,quad_segs=12) for d in PATHS if ground or not d.startswith(('M4 57','M30 57'))]
    g+=[LineString(parse(d)).buffer(w,quad_segs=12) for d in EXTRA]
    g.append(Point(51,30.5).buffer(w+0.2,quad_segs=12))
    return affinity.scale(unary_union(g),1,-1,origin=(0,0))
def place(g,cx,cy,width):
    minx,miny,maxx,maxy=g.bounds; s=width/(maxx-minx); g=affinity.scale(g,s,s,origin=(minx,miny))
    minx,miny,maxx,maxy=g.bounds; return affinity.translate(g,cx-(minx+maxx)/2,cy-(miny+maxy)/2)
D=40; R=D/2
disc=Point(0,0).buffer(R,quad_segs=96)
designs={}
# A cut-out ring sticker: ring + elephant, ground line runs to the ring
el=place(connected_elephant(1.75,False),0,1.5,29)
gy=el.bounds[1]+0.9
groundbar=disc.intersection(box(-R,gy-1.1,R,gy+1.1))
ringA=disc.difference(disc.buffer(-2.4))
designs['A']=dict(title='A · Cut-out ring  Ø40 mm',sub='Lines only, 1.5 mm thick',
  layers=[(unary_union([ringA,el.intersection(disc),groundbar]),1.5)],bg=True)
# B die-cut elephant, no ring
elB=place(connected_elephant(1.9,True),0,0,45)
designs['B']=dict(title='B · Die-cut elephant  45 mm wide',sub='Just the elephant, 1.5 mm thick',layers=[(elB,1.5)],bg=True)
# C solid disc, raised logo (two heights, one colour)
elC=place(elephant(2.6),0,1,29)
ringC=disc.buffer(-1.4).difference(disc.buffer(-2.4))
designs['C']=dict(title='C · Raised badge  Ø40 mm',sub='1 mm disc + 0.6 mm raised logo',
  layers=[(disc,1.0),(unary_union([elC,ringC]).intersection(disc.buffer(-1)),0.6)],bg=False)
# D name strip, raised
W,H=64,18
plate=box(-W/2,-H/2,W/2,H/2).buffer(-3).buffer(3,quad_segs=16)
elD=place(elephant(2.9),-W/2+11.5,0,15)
t=text_poly('Elephant','/root/.fonts/InstrumentSerif-Regular.ttf',8,0.18); tw=text_poly('Walk','/root/.fonts/InstrumentSerif-Italic.ttf',8,0.18)
tw=affinity.translate(tw,t.bounds[2]+1.8-tw.bounds[0],0); words=unary_union([t,tw])
minx,miny,maxx,maxy=words.bounds; s=(W-27)/(maxx-minx); words=affinity.scale(words,s,s,origin=(minx,miny))
minx,miny,maxx,maxy=words.bounds; words=affinity.translate(words,-W/2+22.5-minx,-(miny+maxy)/2)
designs['D']=dict(title='D · Name strip  64 × 18 mm',sub='1 mm plate + 0.6 mm raised logo',
  layers=[(plate,1.0),(unary_union([elD,words]).intersection(plate.buffer(-0.8)),0.6)],bg=False)
REF_VOL=3465; REF_MIN=37.6
import pickle; pickle.dump(designs,open('sticker/designs.pkl','wb'))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import PathPatch; from matplotlib.path import Path
from shapely.geometry.polygon import orient
def patch(g,**kw):
    v=[];c=[]
    for p in ([g] if g.geom_type=='Polygon' else g.geoms):
        p=orient(p)
        for r in [p.exterior]+list(p.interiors):
            cc=list(r.coords); v+=cc; c+=[Path.MOVETO]+[Path.LINETO]*(len(cc)-2)+[Path.CLOSEPOLY]
    return PathPatch(Path(v,c),**kw)
fig,axs=plt.subplots(1,4,figsize=(17,5.2),gridspec_kw={'width_ratios':[44,48,44,68]})
for ax,(k,d) in zip(axs,designs.items()):
    vol=sum(g.area*h for g,h in d['layers'])
    if d['bg']: ax.add_patch(plt.Rectangle((-34,-24),68,48,color='#EDEDE8'))
    ax.add_patch(patch(d['layers'][0][0],color='#1c1c1c'))
    if len(d['layers'])>1: ax.add_patch(patch(d['layers'][1][0],color='#4a4a4a'))
    ax.set_aspect('equal'); ax.autoscale(); ax.axis('off')
    ax.set_title(f"{d['title']}\n{d['sub']}\n≈{vol:.0f} mm³ · {100*vol/REF_VOL:.0f}% of the magnet's plastic",fontsize=10)
plt.tight_layout(); plt.savefig('sticker/EW-sticker-options.png',dpi=140)
for k,d in designs.items(): print(k, round(sum(g.area*h for g,h in d['layers'])), [g.geom_type for g,_ in d['layers']], len(getattr(d['layers'][-1][0],'geoms',[1])))
