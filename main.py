import os
from bisect import*
n=os.listdir('/input')[0]
d=list(map(int,open('/input/'+n).read().split()))
i,o=1,[]
for _ in range(d[0]):
 m=d[i];i+=1;b=[]
 for x in d[i:i+m]:
  j=bisect_left(b,x);b[j:j+1]=[x]
 i+=m;o+=[str(len(b))]
os.makedirs('/output',exist_ok=True)
open('/output/'+n[:-3]+'.out','w').write('\n'.join(o)+'\n')
