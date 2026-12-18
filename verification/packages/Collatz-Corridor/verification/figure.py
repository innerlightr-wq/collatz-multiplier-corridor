"""Regenerate the coordinates in Figure 1 from the signed log bounds.
The final decimal conversion is for display only.
"""
from decimal import Decimal, localcontext
from intervals import change, read, records

def share(value):
    with localcontext() as context:
        context.prec = 70
        bits = Decimal(value.numerator) / Decimal(value.denominator)
        return format(Decimal(100) * Decimal(2)**(-bits), '.4f')

def main():
    a,b = read(500),read(300)
    bounds = [change(a,b,side) for side in (0,1)]
    scale = 10**18
    print('M / M in 10^18 steps / retained percent')
    points = []
    for n,_ in records(7*scale):
        M = n + 34
        if not 3*scale//10 < M < 7*scale:
            continue
        lo,hi = [share(h*M+z) for h,z in bounds]
        assert lo == hi
        print(M, format(Decimal(M)/scale,'.6f'), lo)
        points.append(M)
    assert len(points) == 11

if __name__ == '__main__':
    main()
