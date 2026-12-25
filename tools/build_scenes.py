# Usage: python3 build_scenes.py WORKDIR ART_DIR      (after: node render_scenes.js WORKDIR)
# Turns each <id>.color.png + <id>.lines.png into ART_DIR/<id>.js and a <id>.jpg thumbnail.
import sys,os,glob,json,base64,re
import cv2,numpy as np
from scipy import ndimage as nd
work,out=sys.argv[1:3]
src=open(os.path.join(out,'pictures.js')).read()
pal=np.array([[int(h[i:i+2],16) for i in (5,3,1)] for h in re.findall(r'"(#[0-9a-f]{6})"',src)]+[[255,255,255]])
e=lambda im:'data:image/png;base64,'+base64.b64encode(cv2.imencode('.png',im,[16,9])[1]).decode()
for f in sorted(glob.glob(work+'/*.color.png')):
  id=os.path.basename(f)[:-10]
  col=cv2.imread(f).astype(int);a=1-cv2.imread(f.replace('.color.','.lines.'),0)/255.
  r,k=nd.label(a<.4);size=np.bincount(r.ravel(),minlength=k+1)
  lab=np.zeros(r.shape,'uint8');areas=[None];slivers=0
  for q,box in enumerate(nd.find_objects(r),1):
    hit=r[box]==q;u,n=np.unique(col[box][hit],axis=0,return_counts=True);c=int(((pal-u[n.argmax()])**2).sum(1).argmin());white=c==len(pal)-1
    if size[q]<200:
      if white and size[q]>40: lab[box][hit]=255      # shine in an eye
      else: slivers+=1                                 # joins its nearest neighbour
      continue
    areas.append(None if white else c);lab[box][hit]=len(areas)-1
  assert len(areas)<255
  ix=nd.distance_transform_edt(lab==0,return_distances=False,return_indices=True);lab=lab[ix[0],ix[1]]
  al=(np.round(a*15)*17).astype('uint8');ink=np.dstack([np.full_like(al,v) for v in (52,38,43)]+[al]);ink[al==0]=0
  s='// Generated: outlines, an area map (pixel value = area number), and each area\'s reference pencil.\nART[%s] = {\n  areas: %s,\n  lines: "%s",\n  map: "%s"\n};\n'%(json.dumps(id),json.dumps(areas),e(ink),e(lab))
  open(f'{out}/{id}.js','w').write(s)
  cv2.imwrite(f'{out}/{id}.jpg',cv2.resize(cv2.imread(f),(360,512),interpolation=cv2.INTER_AREA),[1,82])
  print(id,len(areas)-1,'areas',slivers,'slivers',len(s)//1024,'KB')
