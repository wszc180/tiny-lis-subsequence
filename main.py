import bisect,glob
[n]=glob.glob('/input/*')
t=map(int,open(n).read().split())
f=open('/output/'+n[7:-2]+'out','w');N=next
for _ in[0]*N(t):
 b=[]
 for _ in[0]*N(t):b[(j:=bisect.bisect_left(b,x)):j+1]=(x:=N(t)),
 print(len(b),file=f)
