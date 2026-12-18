"""Compute the first three early maxima from scratch by forward propagation."""
from functools import lru_cache

@lru_cache(None)
def moves(d,h):
    out=[]
    for a in [0,1]:
        b=(a+h)%2
        e=d+b-a
        g,r=divmod(3**(a+max(e,0)-max(d,0))*h+3**max(e,0)*a-3**max(-e,0)*b,2)
        if r:raise ArithmeticError
        if g>0 and (not e or g%3):
            out.append((a,b,g))
    return out

def run():
    records={}
    k=0
    for t in range(1,1055):
        while 3**k<1<<t:
            k+=1
        if not records or 3**k*(1<<prev)<3**records[prev]*(1<<t):
            records[t]=k
            prev=t
    if list(records.items())!=[(1,1),(3,2),(11,7),(19,12),(84,53),(569,359),(1054,665)]:
        raise ArithmeticError(records)
    print('Upper records',list(records.items()))
    peaks={79:(52,51,20),564:(358,357,20),1049:(664,663,20)}
    best={79:41,564:164,1049:269}
    paths={(0,0,4):(1,4)}
    k=0
    for t in range(1,1050):
        while 3**k<1<<t:
            k+=1
        band=range(k,k+2+int(3**(k+3)<=32<<t))
        nxt={}
        for (i,j,h),(cnt,highest) in paths.items():
            for a,b,g in moves(j-i,h):
                y=i+a,j+b,g
                if (i+a in band and j+b in band) or y==peaks.get(t):
                    old,high=nxt.get(y,(0,0))
                    nxt[y]=old+cnt,max(highest,high,g)
        if t in peaks:
            count,height=nxt.pop(peaks[t])
            if height!=best[t] or (t==79 and count!=1177358):
                raise ArithmeticError(t,count,height)
            print('M',t+39,'count',count,'max H',height)
        paths=nxt
if __name__=='__main__':
    run()
