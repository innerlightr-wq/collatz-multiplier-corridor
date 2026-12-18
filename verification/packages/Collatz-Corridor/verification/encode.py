"""Exercise the lossless map and its inverse on both possible first-run lengths.
All bit streams are represented least-significant bit first.
"""
import csv
from pathlib import Path
from reachable import oddword
from representatives import verify, A,B,T,s,home,peak
from make_witnesses import pair
from replay import walk
from itertools import product

def witnesses():
    with (Path(__file__).parent/'pairs.tsv').open() as f:
        for row in csv.DictReader(f,delimiter='\t'):
            y=tuple(int(row[k]) for k in ('i','j','H'))
            word=oddword(int(row['R_hex'],16),int(row['steps']))
            yield (row['path'],y),word

def switch(word,num):
    for k,t in enumerate([9,11,30,49]):
        verify((word>>t)&3 in (1,2))
        word=(word & ~(3<<t)) | ((1+((num>>k)&1))<<t)
    return word

def decode(word,blocks):
    n=0
    for z in range(blocks):
        for k,t in enumerate([9,11,30,49]):
            bits=(word>>(1054*z+t))&3
            verify(bits in (1,2))
            n+=(bits-1)<<(4*z+k)
    return n

def check_word(word,blocks,cap):
    L=sum(len(m)-1 for m in blocks)
    R,X=pair(s,word,L)
    verify(oddword(R,L)==word)
    states=iter(walk(R,X,0,0,L))
    verify(next(states)==s)
    base=0
    maxh=4
    for M in blocks:
        for band in M[1:]:
            i,j,h=next(states)
            verify(i-base in band and j-base in band and 0<h<=cap)
            maxh=max(h,maxh)
        base+=M[-1][0]
    verify((i-base,j-base,h)==s)
    return maxh

def main():
    data=dict(witnesses())
    b=data['B',s]
    for num in range(16):
        w=switch(b,num)
        verify(decode(w,1)==num and check_word(w,[B],31)==31)
    print('All 16 distinct B returns lift to pairs with peak H = 31')
    # p=1 at phase zero, complete preceding run lengths 23 or 24.
    # Two possible changes of first run are tested even without requiring
    # that all four pairings occur at a phase of the irrational rotation.
    z=data['peak',s]&((1<<480)-1)
    cut=list(walk(*pair(s,z,480),0,0,407))[-1]
    a=data['shortA',cut]
    original=sum(b<<(1054*k) for k in range(24))+(z<<(1054*24))
    for prior,first in product([23,24],repeat=2):
        u=z>>407
        front=sum(switch(b,(u>>(4*k))&15)<<(1054*k) for k in range(22))
        n=1054*22
        for j in range(prior-22-int(first==23)):
            front+=b<<n
            n+=1054
        if first==23:
            front+=data['entry',s]<<n
            n+=486
            deleted=1
        else:
            front+=data['A',s]<<n
            n+=485
            deleted=0
        middle=(original>>deleted)&((1<<(24*1054+407-deleted))-1)
        out=front+(middle<<n)+(a<<(n+24*1054+407-deleted))
        blocks=[B]*prior+[A]+[B]*first+[A]
        c=check_word(out,blocks,31)
        recover=(out>>n)&((1<<(24*1054+407-deleted))-1)
        recovered=deleted+(recover<<deleted)+(decode(out,22)<<(24*1054+407))
        verify(recovered==original)
        print('Prior and first run B counts',prior,first,'recovered the entire input, cap',c)
if __name__=='__main__':
    main()
