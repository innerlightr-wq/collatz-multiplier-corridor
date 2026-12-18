"""Verify all raw extrema using the alternative transfer code from draft v0.2."""
from pathlib import Path
from fractions import Fraction as Q
import sys,subprocess,tempfile
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
if not __debug__:raise RuntimeError('Assertions must be enabled')
root=Path(__file__).resolve().parent/'verification'
with tempfile.TemporaryDirectory() as temp:
    exe=Path(temp)/'bounds'
    subprocess.run(['g++','-std=c++17','-O3','bounds.cpp','-lgmpxx','-lgmp','-o',str(exe)],cwd=root/'second',check=True)
    for d in (300,500):
        lines=(root/f'd{d}.txt').read_text().splitlines()
        for k in (6,10,11,12,13,23):
            rows=subprocess.check_output([str(exe),str(d),str(k),'23'],cwd=temp,text=True).splitlines()
            assert len(rows)==5
            group=[line.split() for line in lines if line.split()[1]==str(k)]
            assert len(group)==3
            for fields in group:
                D,K,letter,n,live,*x=fields
                assert rows[0].split()==[D,K,'23',live,n]
                name,a,b,c,e=rows['BCT'.index(letter)+1].split()
                assert name==letter
                assert (Q(int(a),int(b)),Q(int(c),int(e)))==tuple(Q(int(x[i+3]),int(x[i+4])) for i in (0,5))
                assert int(x[14])==int(rows[4].split()[1])
            print('Every extremum and starting weight agrees for D =',d,'k =',k,flush=True)
