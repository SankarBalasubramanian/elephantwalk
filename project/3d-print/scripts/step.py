import numpy as np, os
from shapely.geometry.polygon import orient
from OCP.gp import gp_Pnt, gp_Vec, gp_Ax2, gp_Dir
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakePolygon, BRepBuilderAPI_MakeFace
from OCP.BRepPrimAPI import BRepPrimAPI_MakePrism, BRepPrimAPI_MakeCylinder
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
from OCP.TopoDS import TopoDS_Compound
from OCP.BRep import BRep_Builder
from OCP.ShapeFix import ShapeFix_Face, ShapeFix_Shape
from OCP.STEPControl import STEPControl_Writer, STEPControl_AsIs
from OCP.Interface import Interface_Static
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp

def wire(coords,z):
    mp=BRepBuilderAPI_MakePolygon()
    pts=list(coords)[:-1]
    for x,y in pts: mp.Add(gp_Pnt(float(x),float(y),z))
    mp.Close(); return mp.Wire()
def prisms(geom,h,z0=0,tol=0.015):
    geom=geom.simplify(tol)
    bb=BRep_Builder(); comp=TopoDS_Compound(); bb.MakeCompound(comp)
    for p in ([geom] if geom.geom_type=='Polygon' else geom.geoms):
        if p.is_empty: continue
        p=orient(p,1.0)
        mf=BRepBuilderAPI_MakeFace(wire(p.exterior.coords,z0))
        for r in p.interiors: mf.Add(wire(r.coords,z0))
        fx=ShapeFix_Face(mf.Face()); fx.Perform()
        bb.Add(comp,BRepPrimAPI_MakePrism(fx.Face(),gp_Vec(0,0,h)).Shape())
    return comp
def cut(a,b):
    op=BRepAlgoAPI_Cut(a,b); op.Build(); assert op.IsDone(); return op.Shape()
def pockets(shape,pts,d=10.4,h=2.2):
    bb=BRep_Builder(); comp=TopoDS_Compound(); bb.MakeCompound(comp)
    for x,y in pts: bb.Add(comp,BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x,y,-1),gp_Dir(0,0,1)),d/2,h+1).Shape())
    return cut(shape,comp)
def vol(s):
    g=GProp_GProps(); BRepGProp.VolumeProperties_s(s,g); return g.Mass()
def save(shapes,name):
    Interface_Static.SetCVal_s("write.step.schema","AP214")
    Interface_Static.SetCVal_s("write.step.unit","MM")
    w=STEPControl_Writer()
    for s in shapes:
        sf=ShapeFix_Shape(s); sf.Perform(); s=sf.Shape()
        ok=BRepCheck_Analyzer(s).IsValid()
        w.Transfer(s,STEPControl_AsIs)
        print(f'  {name}: valid={ok} volume={vol(s):.0f} mm3')
    w.Write(f'step/{name}.step')

os.makedirs('step',exist_ok=True)
ns={}; exec(open('black/../black.py').read().split('# ---------- preview')[0],ns)
# 1 cut-out silhouette
s=pockets(prisms(ns['SIL'],3.6),[(-9,-16.5),(9,-16.5)]); save([s],'EW-black-1-cutout-silhouette')
# 2 engraved plate / round
def engr(outline,art,mags,name):
    base=pockets(prisms(outline,4.0),mags)
    groove=prisms(art.intersection(outline.buffer(-1.2)),2.0,3.0)
    save([cut(base,groove)],name)
engr(ns['PLATE'],ns['ART2'],[(-20,0),(20,0)],'EW-black-2-engraved-nameplate')
engr(ns['circle'],ns['ART3'],[(0,0)],'EW-black-2-engraved-round')
# two-colour versions (base + raised logo as two bodies)
ns2={}; exec(open('build.py').read().split('# previews')[0].replace("base.export(","pass #").replace("top.export(","pass #").replace("both.export(","pass #").replace("sc.export(","pass #"),ns2)
for nm,o,a,m in [('EW-2colour-round',ns2['circle'],ns2['art1'],[(0,0)]),('EW-2colour-nameplate',ns2['plate'],ns2['art2'],[(-20,0),(20,0)])]:
    save([pockets(prisms(o,3.6),m), prisms(a.intersection(o.buffer(-1.0)),1.2,3.6)],nm)
