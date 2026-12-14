# Tile of paint scoring, rain residues and peened grain. Channels are masks, not colour.
import numpy as np, math
from PIL import Image, ImageDraw,ImageFilter
from pathlib import Path
source=Path(__file__).resolve().parent
root=source.parent.parent
work=root/'scratch'/'rebuild'
work.mkdir(parents=True,exist_ok=True)
rng=np.random.default_rng(654352)
N=2048
def tile(fr):
    img=Image.new('L',(N,N))
    d=ImageDraw.Draw(img)
    def stroke(points,fill,width=1):
        x,y=points[0]
        for i in ([0,N] if x<400 else ([-N,0] if x>N-400 else [0])):
            for j in ([0,N] if y<700 else ([-N,0] if y>N-700 else [0])):
                d.line([(a+i,b+j) for a,b in points],int(fill),int(width))
    for _ in range(2300 if fr else 4300):
        x,y=rng.uniform(size=2)*N
        if fr:
            w=rng.choice([1,1,1,2,3,6,9,16])
            l=min(650,rng.exponential(115)+8)
            v=rng.uniform(50,244)
            for q in range(0,int(l),5):
                z=x+rng.uniform(-1,1)
                stroke([(x,y+q),(z,y+q+6)],v*(1-q/l),max(1,w*(1-q/l)))
                x=z
        else:
            a=rng.uniform(0,math.pi*2);length=min(320,rng.exponential(28)+2)
            w=rng.choice([1,1,1,2,2,3])
            for j in range(1+(rng.integers(2,9) if rng.random()<.12 else 0)):
                l=length*rng.uniform(.35,1.25);dx,dy=math.cos(a)*l,math.sin(a)*l
                stroke([(x,y),(x+dx*.54+rng.normal(),y+dy*.54+rng.normal()),(x+dx,y+dy)],rng.uniform(70,250),w)
                a+=rng.normal(0,.028);x+=rng.normal(0,6);y+=rng.normal(0,5)
    return img.filter(ImageFilter.GaussianBlur(1.6 if fr else .43))
a=tile(False);b=tile(True)
c=Image.fromarray(np.uint8(np.clip(rng.normal(123,39,(N,N)),0,255))).filter(ImageFilter.GaussianBlur(.54))
Image.merge('RGB',(a,b,c)).save(work/'patina.png')
