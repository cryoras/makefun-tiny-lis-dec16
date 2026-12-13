from bisect import*
from glob import*
next(d:=map(int,open(f:=glob('/input/*')[0]).read().split()))
w=open('/output/'+f[7:-2]+'out','w').write
for n in d:
 t=[]
 for x in map(next,[d]*n):i=bisect(t,x-1);t[i:i+1]=x,
 w(f'{len(t)}\n')
