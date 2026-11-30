from fractions import Fraction as F
from pathlib import Path
import subprocess
# Pass 1: forward calculations from exhibits, using exact integer/rational math.
rev=48000*150
prior=rev-48000*(24+30)-2208000
now=rev-48000*(34+35)-2448000
supply=48000*8-60000; staff=48000*4-36000
assert (rev,prior,now,prior-now,supply,staff,now+supply+staff)==(7200000,2400000,1440000,960000,324000,156000,1920000)
assert F(120000,supply+staff)==F(1,4)
assert now+F(9,10)*48000*12-96000==1862400
raw=120*5*30+1800*8
sold=min(180,150)*120+min(45,150)*240
cash=sold*(96-32)-1123200
assert (raw,sold,cash,F(3240000,cash))==(32400,28800,720000,F(9,2))
assert F(1123200+648000,64)==27675
assert (18000+8640)*64-1123200==581760
assert round(3240000/581760,4)==5.5693
caps=[1500*160*F(9,10),1000*160*F(3,4),1200*160*F(9,10)]
assert caps==[216000,120000,172800]
assert 144000*F(7,2)-4000-120000*F(7,2)==80000
assert 144000*F(7,2)-16000-120000*F(7,2)==68000
assert 150000*F(7,2)-16000-(144000*F(7,2)-4000)==9000
assert 144000+F(12000,F(7,2))==F(1032000,7)
assert 136000*F(7,2)-4000==472000
# Pass 2: reverse reconciliation independent of the above intermediate values.
assert 2400000+2592000+2208000==7200000
assert 1440000+3312000+2448000==7200000
assert 480000+240000+240000==960000
assert 1920000-1440000+96000==48000*12
assert 1800000+120000==1920000
assert 32400-3600==28800
assert (720000+1123200)//64==28800
assert 27675*64-1123200==3240000//5
assert 9675+18000==27675
assert 500000+4000==144000*F(7,2)
assert 488000+16000==144000*F(7,2)
assert 509000+16000==150000*F(7,2)
assert (147428-144000)*F(7,2)<12000<(147429-144000)*F(7,2)
assert (144000-8000)*F(7,2)-4000==472000
# Document checks: all packets must be six Letter pages; no missing-glyph squares.
for p in Path('practice-packages/2026-12').glob('*.pdf'):
    info=subprocess.check_output(['pdfinfo',str(p)],text=True)
    assert 'Pages:           6' in info and '612 x 792 pts' in info
    text=subprocess.check_output(['pdftotext','-layout',str(p),'-'],text=True)
    assert '\u25a0' not in text
    pages=text.split('\f')[:6]
    assert all('INTERVIEWER ONLY' not in x for x in pages[:3])
    assert all('INTERVIEWER ONLY' in x for x in pages[3:])
    print(p.name, '6 Letter pages; candidate/guide separation and glyphs OK')
print('Two exact arithmetic passes: PASS')
