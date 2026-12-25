# Step 2: close gaps in the outlines, give each area its reference color, write art.js.
# Usage (same work folder, after step 1): python3 2_build_art.py /path/to/art.js
# Gap lines and area colors below are for the castle picture.
import sys,cv2,numpy as np,json,base64
from scipy import ndimage as nd
n=np.load('n.npy').astype('float32');m=np.load('m.npy')
ink=np.zeros(m.shape,'uint8')
for p in [[(330,608),(350,632),(390,647),(432,654)],[(328,658),(432,654)],[(893,602),(897,641)],
 [(776,655),(822,650)],[(857,646),(920,638)],[(950,633),(1034,628)],[(1058,630),(1076,627)],[(1152,628),(1200,638)],
 [(0,632),(48,622)],[(128,624),(144,624)],[(903,1046),(978,1049)],[(547,926),(560,952)],[(573,1050),(562,1082)]]:
  cv2.polylines(ink,[np.array(p,'int32')],False,255,9,cv2.LINE_AA)
a=np.clip((.8-n)/.5,0,1)*nd.binary_dilation(m,iterations=3)
a=np.maximum(a,ink/255.)
C=9;a=a[C:-C,C:-C]
m=a>.4
r,k=nd.label(~m)
P=dict(sky='#7cc4ec',cloud='#cfe0f4',pink='#f48fb1',red='#df4350',skin='#fbcba8',yellow='#f8c630',orange='#ef8a3c',honey='#dd9a45',brown='#8a5636',cream='#fbe6b0',spring='#d0e58f',light='#9fd067',leaf='#479a55',teal='#3ba79d',blue='#3f6fc4',lav='#b99fe2',purple='#7a56b3',grey='#b4b1bf',coal='#4d4b59')
keys=list(P)
pts={}
old={}
for t in open('old.txt').read().split('|'):
  q=t.split()
  if len(q)==4: old[int(q[0])]=(int(q[2]),int(q[3]))
G=dict(sky=[4],cloud=[6,7],red=[5,9,10,16,20,57,72,70,95,139,126,130,128,140,131,137,122,133],
purple=[8,14,15,103,99],cream=[13,21,23,56,94,37,38,42,43,77,(86,87,90,93)],grey=[24,111],lav=[11,18,19,110,113,114,112],
yellow=[17,25,26,27,28,36,41,55,45,47,105,92,102,75,83,84,74,80],brown=[33,34,39,40,53,(100,104),119,120],
teal=[35,82],coal=[30,31,52,54,62,63,64,65,44,46,48,49,50,51],leaf=[67,69,118,123,142,143,117,141,144,124],
honey=[60,73,76,115,116],skin=[79,61,81,85,88],pink=[89,97,101,109,108,121,127,134,135,125,138,(129,132),136],
blue=[91,106,107],orange=[96,98],light=[58,59])
new=dict(light=[(600,850),(1075,800),(600,672)],spring=[(30,680),(230,650),(1050,665),(1165,680),(890,650),(970,660)],leaf=[(420,615),(810,600),(600,650)],teal=[(960,590)],skin=[(367,985)],honey=[(585,1000)],sky=[(20,600),(1180,600)])
new['leaf'].pop()
lab=np.zeros(m.shape,'uint8');cols=[None];seen={}
def put(c,ps):
  L=None
  for x,y in ps:
    q=r[y-C,x-C]
    if q==0: print('on line',c,x,y);continue
    if q in seen: print('dup',c,(x,y),cols[seen[q]]);continue
    if L is None: cols.append(keys.index(c));L=len(cols)-1
    seen[q]=L;lab[r==q]=L
for c,v in new.items():
  for p in v: put(c,[p])
for c,v in G.items():
  for p in v: put(c,[old[z] for z in (p if isinstance(p,tuple) else (p,))])
sz=np.bincount(r.ravel())
for q in range(1,k+1):
  if sz[q]>60 and q not in seen:
    y,x=np.argwhere(r==q)[sz[q]//2];lab[r==q]=255;print('unassigned',sz[q],x+C,y+C)
for x0,y0 in [(507,935),(385,977),(708,917)]:
  q=r[y0-C,x0-C]
  if q and q not in seen: lab[r==q]=255
# grow under the lines
ix=nd.distance_transform_edt(lab==0,return_distances=False,return_indices=True)
lab=lab[ix[0],ix[1]]
H,W=lab.shape
al=(np.round(a*15)*17).astype('uint8')
bgra=np.dstack([np.full_like(al,52),np.full_like(al,38),np.full_like(al,43),al]);bgra[al==0]=0
e=lambda im:'data:image/png;base64,'+base64.b64encode(cv2.imencode('.png',im,[16,9])[1]).decode()
s='// Generated from the drawing: outlines, an area map (pixel value = area number), and each area\'s reference color.\nconst ART = {\n  w: %d, h: %d,\n  pencils: %s,\n  areas: %s,\n  lines: "%s",\n  map: "%s"\n};\n'%(W,H,json.dumps([[a,b] for a,b in P.items()]),json.dumps(cols),e(bgra),e(lab))
open(sys.argv[1],'w').write(s);print(W,H,len(cols),len(s))
c=np.array([[255,255,255]]*256,'uint8')
for i,z in enumerate(cols):
  if i: h=P[keys[z]];c[i]=[int(h[5:7],16),int(h[3:5],16),int(h[1:3],16)]
v=c[lab]*(1-a[...,None]);cv2.imwrite('ref.png',v)
