from bisect import*
import os
f=os.listdir('/input')[0]
a=[*map(int,open('/input/'+f).read().split())]
i=1;r=[]
for _ in range(a[0]):
 n=a[i];i+=1;d=[]
 for x in a[i:i+n]:
  p=bisect_left(d,x);d[p:p+1]=x,
 i+=n;r+=len(d),
open('/output/'+f[:-2]+'out','w').write('\n'.join(map(str,r)))
