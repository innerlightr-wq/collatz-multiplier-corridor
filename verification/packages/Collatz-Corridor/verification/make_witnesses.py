"""Build short integer witnesses independently of the old path tables.
Run from this directory. Output is written to stdout.
"""
from representatives import A,B,T,s,peak,home,verify
from functools import lru_cache

@lru_cache(None)
def edges(d,h):
    out=[]
    for a in (0,1):
        for b in (0,1):
            e=d+a-b
            g,rem=divmod(2*h-a*3**max(d,0)+b*3**max(-d,0),
                         3**(a+max(d,0)-max(e,0)))
            if rem==0 and g>0 and (not e or g%3):
                out.append((a,b,g))
    return out

def reverse(masks,end,cap=None):
    # Store the first word, earliest parity at bit zero.
    table={end:(end[2],0)}
    for band in masks[-2::-1]:
        nxt={}
        for (i,j,h),(c,w) in table.items():
            for a,b,g in edges(j-i,h):
                if i-a in band and j-b in band and (cap is None or g<=cap):
                    key=(i-a,j-b,g)
                    opt=max(c,g),2*w+a
                    if key not in nxt or opt<nxt[key]:
                        nxt[key]=opt
        table=nxt
    return table

def pair(y,w,L):
    i,j,h=y
    f,g=3**max(i-j,0),3**max(j-i,0)
    val,scale=0,1
    modulus=1<<L
    for t in range(L):
        if (w>>t)&1:
            val=3*val+(1<<t)
            scale=3*scale
    R=(-val*pow(scale,-1,modulus))%modulus
    while g*R<=h or (g*R-h)%f:
        R+=modulus
    return R,(g*R-h)//f

def emit(name,y,cw,L,ending=False):
    c,w=cw
    if ending:
        word='01001'+'011'*9+'0011100'
        w+=int(word[::-1],2)<<L
        L+=39
    R,X=pair(y,w,L)
    print(name,*y,c,L,format(R,'x'),format(X,'x'),sep='\t')

def main():
    print('path','i','j','H','cost','steps','R_hex','X_hex',sep='\t')
    for name,mask,end in [('B',B,(665,665,4)),('A',A,home),
                          ('entry',B[:487],(307,307,6)),('peak',T,peak)]:
        emit(name,s,reverse(mask,end,31)[s],len(mask)-1,name=='peak')
    for n,m in [(84,53),(569,359),(1054,665)]:
        mask=B[:n-5]+[(m-2,m-1)]
        emit(str(n),s,reverse(mask,(m-1,m-2,20),31)[s],n-5,True)
    left=reverse(T[407:],peak)
    right=reverse(A[407:],home)
    for y in sorted(left):
        emit('shortT',y,left[y],73)
        emit('shortA',y,right[y],78)

if __name__=='__main__':
    main()
