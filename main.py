from bisect import*
import os
f,=os.listdir('/input')
a=map(int,open('/input/'+f).read().split());next(a)
w=open('/output/'+f[:-2]+'out','w')
for n in a:
 t=[]
 for x in map(next,[a]*n):
  j=bisect_left(t,x);t[j:j+1]=x,
 print(len(t),file=w)