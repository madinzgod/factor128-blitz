import os
from math import gcd as G,isqrt as S
b=bytearray(b"\x01")*10001;b[0]=b[1]=0
for i in range(2,101):
 if b[i]:b[i*i:10001:i]=bytes((10000-i*i)//i+1)
SM=[i for i,v in enumerate(b)if v]
from math import prod
PR=prod(SM)
def prime(n):
 if n<4759123141:A=(2,7,61)
 elif n<1122004669633:A=(2,13,23,1662803)
 elif n<2152302898747:A=(2,3,5,7,11)
 else:A=(2,325,9375,28178,450775,9780504,1795265022)
 d,s=n-1,0
 while d%2==0:d//=2;s+=1
 for a in A:
  x=pow(a%n,d,n) if a%n else 1
  if x in(1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return False
 return True
def brent(n,c,y):
 g=r=q=1;x=ys=y
 while g==1:
  x=y
  for _ in range(r):y=(y*y+c)%n
  k=0
  while k<r and g==1:
   ys=y
   for _ in range(min(512,r-k)):
    y=(y*y+c)%n;q=q*(x-y)%n
   g=G(q,n);k+=512
  r<<=1
 if g==n:
  g=1
  while g==1:ys=(ys*ys+c)%n;g=G(x-ys,n)
 return g
def factor(n,out):
 if n==1:return
 if n<10**8 or prime(n):out.append(n);return
 r=S(n)
 if r*r==n:factor(r,out);factor(r,out);return
 if n>10**12:
  a,b2=r+1,(r+1)**2-n
  for _ in range(256):
   if b2&15 in(0,1,4,9):
    t=S(b2)
    if t*t==b2 and a>t:factor(a-t,out);factor(a+t,out);return
   b2+=a+a+1;a+=1
 c,d=1,brent(n,1,2)
 while d==n:c+=2;d=brent(n,c,2+c)
 factor(d,out);factor(n//d,out)
def solve(n):
 out,g=[],G(n,PR)
 if g>1:
  for p in SM:
   if g%p==0:
    while n%p==0:out.append(p);n//=p
    while g%p==0:g//=p
    if g==1:break
 if n>1:factor(n,out)
 return" ".join(map(str,sorted(out)))
def main():
 i,o=os.getenv("MAKEFUN_INPUT_DIR","/input"),os.getenv("MAKEFUN_OUTPUT_DIR","/output")
 name=os.listdir(i)[0]
 data=open(i+"/"+name).read().split()
 cache,lines={},[]
 for t in data[1:1+int(data[0])]:
  n=int(t)
  if n not in cache:cache[n]=solve(n)
  lines.append(cache[n])
 os.makedirs(o,exist_ok=True)
 open(o+"/"+name[:-3]+".out","w").write("\n".join(lines)+"\n")
main()