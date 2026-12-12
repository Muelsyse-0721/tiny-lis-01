from bisect import*
import os
f=os.listdir('/input')[0]
a=map(int,open('/input/'+f).read().split());next(a);w=open(f'/output/{f[:-2]}out','w')
for n in a:
 t=[]
 while n:n-=1;j=bisect_left(t,x:=next(a));t[j:j+1]=[x]
 print(len(t),file=w)