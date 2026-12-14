import glob
f=glob.glob('/input/*')[0];t=iter(open(f).read().split());o=[];n=lambda:int(next(t))
for _ in[0]*n():
 R=n();C=n();g=''.join(next(t)for _ in[0]*R)
 m=s=e=0
 for i,c in enumerate(g):m|=(c!='#')<<i;s|=(c=='S')<<i;e|=(c=='E')<<i
 b=((1<<R*C)-1)//((1<<C)-1)<<C-1;v=q=s;d=0
 while q and not q&e:q=m&~v&((q&~b)*2|q>>1&~b|q<<C|q>>C);v|=q;d+=1
 o+=str(d if q else-1),
open('/output/'+f[7:-2]+'out','w').write('\n'.join(o))
