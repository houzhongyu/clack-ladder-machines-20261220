import posix
name, = posix.listdir('/input')
count = int(open('/input/' + name).readline()[2:])
rows = """2143 5.7 16 103 25e7 -64.26 52.96 7.783 -13e3
21435 3.58 3.98 485 1e3 8e7 8.44 7.5 -1110 442 1e4
214356 5.4 5.5 270 1e3 4e3 6e8 1.4 1.5 41 -840 -88 -1e6
3172564 4 7.53 7.57 3690 3e6 1e9 2e13 -8.8611 -2.066 -1.983 -10.7 1e3 1e5 1e7
31725684 1.6 1.62 1.66 13 4e3 8e3 48e8 5e9 -13.4 6 -12 -50 925 -9470 6e7 -4e7
317482695 1 3 8 124 464 4e3 4070 289e8 29e9 -236 229 -271 656 -2140 -7280 8 1e6 -1e8
13457a2869 7 10 6e3 2e4 2e6 23e5 5e6 54e6 2e11 229e9 4.2 1.39 3.8 12.6 160 -585 1170 -164 -17e3 1e5""".splitlines()
if 3<count<11:
 c,*q=rows[count-4].split()
 o=[int(z,16)for z in c]
 q=[*map(float,q)]
 x,w=q[:count],q[count:]
 while 1:
  t,h=1e99,-2
  if w[0]<0:t,h=-x[0]/w[0],-1
  for i in range(count-1):
   d=w[i]-w[i+1]
   if d>0 and(e:=(x[i+1]-x[i])/d)<t:t,h=e,i
  if h<-1:break
  x=[x[i]+w[i]*t for i in range(count)]
  if h<0:w[0],x[0]=-w[0],0
  else:
   a,b=o[h],o[h+1]
   e=2*(a*w[h]+b*w[h+1])/(a+b)
   w[h],w[h+1]=e-w[h],e-w[h+1]
   x[h]=x[h+1]=(x[h]+x[h+1])/2
 s=.2*max(x)/max(map(abs,w))
 x=[x[i]+w[i]*s for i in range(count)]
 j,k=1e15/max(x),1e15/max(map(abs,w))
 x,w=[max(1,round(z*j))for z in x],[round(-z*k)for z in w]
else:
 o=sorted(range(1,count+1),key=lambda z:z^1)
 g=20 if count==11 else 14
 x,w=[g**i for i in range(count)],[-(g-1)**i for i in range(count)]
open('/output/'+name[:-2]+'out','w').write(f'{{"order":{o},"pos":{x},"vel":{w}}}')
