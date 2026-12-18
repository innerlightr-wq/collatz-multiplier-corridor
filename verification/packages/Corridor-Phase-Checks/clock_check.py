"""Run after ./clock >clock.txt. Optional argument is a reference terminal.log."""
from pathlib import Path
from hashlib import sha256
from decimal import Decimal, localcontext
from fractions import Fraction as Q
import sys
if hasattr(sys,'set_int_max_str_digits'): sys.set_int_max_str_digits(0)
counts={}
for row in Path(__file__).with_name('clock.txt').read_text().splitlines():
    n,d,text=row.split()
    key=int(n),int(d)
    counts[key]=int(text)
    print('M',n,'D',d,'digits',len(text),'sha256',sha256(text.encode('ascii')).hexdigest())
assert len(counts)==4
with localcontext() as ctx:
    ctx.prec=48
    vals=[]
    for M in (25815,50542):
        rate=Q(counts[M,500], counts[M,300])
        vals.append(rate)
        excess=rate-1
        print('Excess',M,Decimal(excess.numerator)/Decimal(excess.denominator))
    cross=vals[1]/vals[0]-1
    print('Cross-ratio minus one',Decimal(cross.numerator)/Decimal(cross.denominator))
if len(sys.argv)>1:
    lines=Path(sys.argv[1]).read_text().splitlines()
    reference={}
    for header,number in zip(lines[::2],lines[1::2]):
        fields=header.split()
        reference[int(fields[1]),int(fields[7])]=int(number.split()[1])
    for key,value in counts.items():
        if value!=reference[key]: raise ArithmeticError(key)
    print('All four integers agree exactly.')
