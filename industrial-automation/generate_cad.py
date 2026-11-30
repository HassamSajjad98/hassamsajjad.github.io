"""Envelope-only layout, millimetres; not fabrication geometry. pip install cadquery"""
import cadquery as cq
from pathlib import Path
out=Path(__file__).parent
assembly=cq.Assembly(name='drying_tunnel')
def box(name,x,y,z,dx,dy,dz,color):
 s=cq.Workplane('XY').box(dx,dy,dz).translate((x,y,z)); assert s.val().isValid(); assembly.add(s,name=name,color=cq.Color(*color))
steel=(.45,.52,.59); blue=(.15,.35,.55); duct=(.65,.72,.78)
box('conveyor',4000,0,100,8000,2400,200,steel)
for i,x in enumerate([2000,4000,6000]):
 for side in [-1,1]: box(f'post_{i}_{side}',x,side*1850,1750,150,150,3500,steel)
 box(f'crossbeam_{i}',x,0,3500,150,3850,150,steel)
 for j in range(2):
  if i==1: y=(-1 if j==0 else 1)*700; z=3100
  else: y=(-1 if j==0 else 1)*1500; z=1100
  box(f'blower_envelope_{i}_{j}',x,y,z,650,500,450,blue)
  if i==1: box(f'nozzle_{i}_{j}',x,y,z-300,550,100,150,duct)
  else: box(f'nozzle_{i}_{j}',x,y- (1 if y>0 else -1)*300,z,550,150,100,duct)
assembly.save(str(out/'gantry.step'))
