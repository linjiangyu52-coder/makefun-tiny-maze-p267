import glob,os
e=os.getenv
p=glob.glob(e('MAKEFUN_INPUT_DIR','/input')+'/*')[0]
t=open(p).read().split()
i=1;o=[]
while i<len(t):
 r,c=map(int,t[i:i+2]);i+=2
 g='#'.join(t[i:i+r]);i+=r
 w=len(g);f=1<<w-1-g.find('S');x=1<<w-1-g.find('E')
 s=int(g.translate({35:'1',46:'0',83:'0',69:'0'}),2)|f-(1<<w)
 d=0
 while f and not f&x:
  f=(f<<1|f>>1|f<<c+1|f>>c+1)&~s;s|=f;d+=1
 o+=[d if f else-1]
open(e('MAKEFUN_OUTPUT_DIR','/output')+'/'+p.split('/')[-1][:-3]+'.out','w').write('\n'.join(map(str,o)))
