"""Compute all six extrema in a second representation and cross-multiply."""
from fractions import Fraction as F
from pathlib import Path
from alternate_caps import compute,earlier,check,require
import sys
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)

def cross(cap):
    data=compute(cap)
    path=Path(__file__).with_name('hi%d.txt'%cap)
    lines=path.read_text().splitlines()
    for letter,est,line in zip('BCT',data[:3],lines[1:4]):
        name,*text=line.split()
        require(name==letter)
        a,b,c,d=map(int,text)
        require(F(a,b)==F(*est[0]) and F(c,d)==F(*est[1]))
    require(data[-1]==int(lines[-1].split()[1]))
    print('Every extremum and z_s agree for cap',cap,flush=True)
    return data
if __name__=='__main__':
    earlier()
    check(cross(300),cross(500))
