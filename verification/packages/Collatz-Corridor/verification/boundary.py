"""Check the boundary comparison in Section 4.1 with integer fractions.
The C++ job boundary.cpp regenerates boundary.txt from the transition rules.
Run terminal.cpp separately for the full optimal-count check.
"""
from decimal import Decimal,localcontext
from pathlib import Path
from fractions import Fraction as Q
import sys
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
if not __debug__: raise RuntimeError('Assertions required')
root=Path(__file__).resolve().parent

def show(x):
    with localcontext() as c:
        c.prec=38
        return format(Decimal(x.numerator)/Decimal(x.denominator),'.16E')

def excess(f):
    return Q(f(500),f(300))-1

def main():
    rows={}; ret={}; extra={}
    for line in (root/'boundary.txt').read_text().splitlines():
        t,*rest=line.split()
        d,*items=map(int,rest)
        if t=='R':
            j,i,c=items
            assert c>0 and (d,j,i) not in ret
            ret[d,j,i]=c
        elif t=='B':extra[d],=items
        else:
            assert t=='K'
            k,n,a,b,c,u=items
            assert 0<c<=a and b>0 and 0<=u<=a-c
            rows[d,k]=n,a,b,c,u
    assert len(ret)==98 and len(rows)==16
    assert 3**15601 < (1<<24727) and 3**16266 > (1<<25781)
    for j in [23,24]:
        changes=[excess(lambda d:ret[d,j,i]) for i in range(j+1)]
        for i in (0,j):
            print('Return B^%d A B^%d'%(i,j-i), show(changes[i]))
            for d in (300,500):
                count=str(ret[d,j,i])
                print('  D',d,'digits',len(count),'first and last 15',count[:15],count[-15:])
        loc=changes.index(min(changes))
        print('Minimum over',j+1,'placements at i =',loc,show(min(changes)))
        if j==23:
            assert Q('4.041823e-15')<changes[0]<Q('4.0418235e-15')
        else:
            assert loc==24 and min(changes)>Q('4.23360e-15')
    def gain(d,k):
        _,a,b,_,_=rows[d,k]
        return Q(a,b)
    for k in (0,1,2,3,4,6,11,23):
        for d in (300,500):
            n,a,b,c,u=rows[d,k]
            assert c==b*ret[d,23,23]
            if k==0:assert n==b==1 and c==a
        print('Continuation length',k,'excess',show(excess(lambda d:gain(d,k))))
    for d in (300,500):
        n,a,b,c,u=rows[d,23]
        assert n=={300:317,500:575}[d]
        assert Q('9.38e-28')<Q(c,a)<Q('9.39e-28')
        assert Q('0.16850')<Q(u,a)<Q('0.16851') and 6*u>a
        print('D',d,'profiles',n,'weight at s',show(Q(c,a)),'at (1,2,169)',show(Q(u,a)))
        lines=(root/('hi%d.txt'%d)).read_text().splitlines()
        assert int(lines[4].split()[1])==b
        for row,label,value in [(2,'C',gain(d,23)),(1,'B',Q(extra[d],b))]:
            name,*text=lines[row].split()
            a1,b1,a2,b2=map(int,text)
            assert label==name and Q(a1,b1)<=value<=Q(a2,b2)
        print('D',d,'both starting-state quotients inside the respective extrema')
    x=excess(lambda d:gain(d,23))
    y=excess(lambda d:Q(extra[d],rows[d,23][2]))
    pi={d:Q(rows[d,23][3],rows[d,23][1]) for d in (300,500)}
    correction=pi[300]/pi[500]-1
    assert 1+x==(1+excess(lambda d:ret[d,23,23]))*(1+correction)
    print('Correction factor minus one',show(correction))
    print('Starting-state x and y',show(x),show(y))
    assert Q('4.50e-15')<x<Q('4.60e-15') and 0<y<Q('2e-16')
    # Counts in the original shortcut clock, without the A/B factorization.
    lines=(root/'terminal.log').read_text().splitlines()
    actual={}
    for head,body in zip(lines[::2],lines[1::2]):
        fields=head.split()
        M,d=int(fields[1]),int(fields[7])
        actual[d,M]=int(body.split()[1])
    for M in (25815,50542):
        print('Full meeting excess at',M,show(excess(lambda d:actual[d,M])))
    t=excess(lambda d:Q(actual[d,50542],actual[d,25815]))
    print('Excess of full-count growth factors',show(t))
    assert Q('4.5189174511402753e-15')<t<Q('4.5189174511402754e-15')
    assert abs(t-x)<Q('1e-40') and t!=x
    print('The two last comparisons are close but distinct as exact fractions.')
if __name__=='__main__':main()
