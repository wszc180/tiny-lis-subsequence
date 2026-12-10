import os
from bisect import*
n=os.listdir('/input')[0]
t=map(int,open('/input/'+n).read().split())
o=''
for _ in[0]*next(t):
 b=[]
 for _ in[0]*next(t):
  x=next(t);b[(j:=bisect_left(b,x)):j+1]=x,
 o+=f'{len(b)}\n'
open('/output/'+n[:-2]+'out','w').write(o)
