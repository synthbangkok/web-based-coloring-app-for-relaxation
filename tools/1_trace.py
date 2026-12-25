# Step 1: photo -> straightened outlines and numbered areas.
# Usage (in an empty work folder): python3 1_trace.py photo.jpg > old.txt
# Corner positions below are for the castle photo. Check v.png for area numbers and leaks.
import sys,cv2,numpy as np
from scipy import ndimage as nd
i=cv2.imread(sys.argv[1],0)
s=1427/1108
src=np.float32([[75,183],[1064,155],[1107,1617],[57,1620]])*s
W,H=1200,1700
g=cv2.warpPerspective(i,cv2.getPerspectiveTransform(src,np.float32([[0,0],[W,0],[W,H],[0,H]])),(W,H),flags=cv2.INTER_CUBIC)
bg=cv2.medianBlur(cv2.resize(cv2.dilate(g,np.ones((25,25))),(W//4,H//4)),31)
n=g/np.maximum(cv2.resize(bg,(W,H)),1)
cv2.imwrite('warp.png',np.clip(n*255,0,255).astype('uint8'))
m=n<0.6
l,k=nd.label(m,np.ones((3,3)));sz=nd.sum(m,l,range(k+1));m=np.isin(l,np.where(sz>120)[0])&m
np.save('m.npy',m);np.save('n.npy',n)
r,k=nd.label(~m);sz=nd.sum(~m,r,range(k+1))
rng=np.random.RandomState(3);c=rng.randint(110,255,(k+1,3)).astype('uint8');c[0]=0
v=c[r];v[m]=0
for j in range(1,k+1):
  if sz[j]>60:
    d=nd.distance_transform_edt(np.pad(r==j,1));y,x=np.unravel_index(d.argmax(),d.shape)
    cv2.putText(v,str(j),(max(0,x-14),y+6),0,.55,(0,0,200),2); print(j,int(sz[j]),x-1,y-1,end=' | ')
cv2.imwrite('v.png',v)
