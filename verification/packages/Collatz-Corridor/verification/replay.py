"""Stand-alone small certificate checker. Only pairs.tsv and Python >=3.9.
The right side of each terminal comparison uses actual integer trajectories.
"""
import csv
from fractions import Fraction as F
from pathlib import Path

def check(ok,*case):
    if not ok:
        raise ArithmeticError(case)

def mask(n,l,u):
    # An allowed count must work throughout the open phase interval.
    # The two neighbouring excluded counts certify completeness.
    rows=[]
    for t in range(n+1):
        k=min(rows[-1]) if t else 0
        while l*3**k < 1<<t:
            k+=1
        check(k==0 or u*3**(k-1)<=1<<t)
        z=k
        while u*3**(z+1)<=32<<t:
            z+=1
        check(z>k and l*3**(z+1)>=32<<t)
        if l==1:
            check(3**(z+1)>32<<t)
        rows.append(tuple(range(k,z)))
    return rows

r,v=F(3**306,2**485),F(3**665,2**1054)
A=mask(485,1/r,v/r)
B=mask(1054,F(1),1/r)
T=A[:480]+[(304,305)]
BA=B+[tuple(k+665 for k in row) for row in A[1:]]
s=(0,0,4)
home=(306,306,4)
peak=(305,304,20)

def walk(R,X,i,j,L):
    check(R>0 and X>0)
    for t in range(L+1):
        h=3**max(j-i,0)*R-3**max(i-j,0)*X
        yield i,j,h
        i+=R%2
        j+=X%2
        R=(R//2 if not R%2 else (3*R+1)//2)
        X=(X//2 if not X%2 else (3*X+1)//2)

def eight():
    ok={}
    for R in range(5,261):
        path=list(walk(R,R-4,0,0,8))
        if all(3**min(i,j)>=1<<t and 3**max(i,j)*2**14 < 3**11<<t
               for t,(i,j,h) in enumerate(path)):
            check(all(h>0 and 3**(max(i,j)+1)<=32<<t for t,(i,j,h) in enumerate(path)))
            ok[R%256]=path[-1]
    check(ok=={31:(6,7,31),159:(7,6,32)})
    print('Eight-step obstruction',ok)

def reverse_T():
    # Least possible peak on the left only. All four input pairs tried.
    cur={peak:(20,1)}
    for row in reversed(T[407:480]):
        old=cur
        cur={}
        for (i,j,h),(c,n) in old.items():
            d=j-i
            for a in [0,1]:
                for b in [0,1]:
                    p,q=i-a,j-b
                    if p not in row or q not in row:
                        continue
                    g,rem=divmod(2*h-a*3**max(d,0)+b*3**max(-d,0),
                                 3**(a+max(d,0)-max(q-p,0)))
                    if rem or g<=0 or (q!=p and g%3==0):
                        continue
                    x=(p,q,g)
                    m,total=cur.get(x,(max(c,g),0))
                    cur[x]=min(m,max(c,g)),total+n
    return cur

def ending(path,l,u):
    # Both multipliers between one and the path-specific reference peak.
    # The fixed suffix starts at path[-40]. Test both baseline extremes.
    tail=path[-40:]
    t0=len(path)-40
    for idx,word in enumerate(['01001'+'011'*9+'0011100','01010'+'110'*9+'1001101']):
        check(''.join(str(y[idx]-x[idx]) for x,y in zip(tail,tail[1:]))==word)
    p=F(3**tail[0][0],1<<t0)
    check(1<=l*p and u*p<F(3**11,2**14))
    for t,(i,j,h) in enumerate(tail,t0):
        check(l*3**min(i,j)>=1<<t and 3**max(i,j)<=p*(1<<t))
        check((1<=h<=20) if t<t0+39 else (h==0 and i==j))

def main():
    eight()
    check(all(BA[t+485]==tuple(306+k for k in B[t]) for t in range(1,1055)))
    check(B[1]==(1,2) and BA[485]!=(306,307,308))
    print('Shift by (485,306) verified at every step 1 through 1054')
    left=reverse_T()
    results={}
    blocks={'B':(B,(665,665,4)),'entry':(B[:487],(307,307,6)),
            'A':(A,home),'peak':(T,peak),'shortT':(T[407:],peak),
            'shortA':(A[407:],home)}
    for n,m in [(84,53),(569,359),(1054,665)]:
        blocks[str(n)]=(B[:n-5]+[(m-2,m-1)],(m-1,m-2,20))
    with (Path(__file__).parent/'pairs.tsv').open() as stream:
        rows=csv.reader(stream,delimiter='\t')
        next(rows)
        for name,*values in rows:
            i,j,h,c,L=map(int,values[:5])
            R,X=[int(x,16) for x in values[5:]]
            key=(name,(i,j,h))
            check(key not in results)
            masks,end=blocks[name]
            extra=name=='peak' or name.isdigit()
            check(L==len(masks)-1+39*extra)
            path=list(walk(R,X,i,j,L))
            check(path[0]==key[1] and path[len(masks)-1]==end,key)
            check(max(y[2] for y in path)==c)
            for band,(a,b,z) in zip(masks,path):
                check(a in band and b in band and z>0 and (a==b or z%3),key)
            if extra:
                ending(path,1/r if name=='peak' else F(1),v/r if name=='peak' else F(1))
            if name=='B':
                for t in (9,11,30,49):
                    a,b,z=path[t]
                    check(a==b and z%4==0 and 3*z<=62)
                    check(a in B[t+1] and a+1 in B[t+1])
                    check(path[t+2]==(a+1,a+1,3*z//4))
                    print('Two common orders 01/10 at',t,path[t],'to',path[t+2])
            results[key]=c
    mandatory={'B','A','entry','peak','84','569','1054'}
    check(all(results[k,s]==31 for k in mandatory))
    check(len(left)==39 and len(results)==2*len(left)+len(mandatory))
    for y,(c,n) in left.items():
        check(results['shortT',y]==c)
        check(results['shortA',y]<=max(25,c))
    check(max(n for c,n in left.values())==4090940 < 2**22)
    check(16**22>=2**73)
    print('Verified',len(results),'integer pairs and',len(left),'short comparisons')
    print('Four switches per B, 22 available copies, 88 bits for 73 inputs')

if __name__=='__main__':
    main()
