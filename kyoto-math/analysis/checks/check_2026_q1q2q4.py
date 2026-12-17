import numpy as np, sympy as sp, math
# 2026 Q4: min side of equilateral triangle containing unit square, over rotation phi
def side(phi):
    H=0
    for k in range(3):
        a=phi+2*math.pi*k/3
        H+=(abs(math.cos(a))+abs(math.sin(a)))/2
    return 2*H/math.sqrt(3)
ph=np.linspace(0,2*math.pi,200001)
s=[side(p) for p in ph]
i=int(np.argmin(s)); print('2026Q4 min',s[i],'at deg',math.degrees(ph[i])%30, 'max',max(s))
print('1+2/sqrt3=',1+2/math.sqrt(3), ' candidates', (math.sqrt(6)+math.sqrt(2))/2, )
# 2026 Q2: union of [dmin(P),dmax(P)]
O=np.array([0,0,0.]);A=np.array([1,0,0.]);B=np.array([.5,math.sqrt(3)/2,0]);C=np.array([.5,math.sqrt(3)/6,math.sqrt(6)/3])
lo,hi=9,0
for t in np.linspace(0,1,2001):
    P=O+t*(A-O)
    ss=np.linspace(0,1,2001); pts=B[None,:]+ss[:,None]*(C-B)[None,:]
    d=np.linalg.norm(pts-P,axis=1)
    lo=min(lo,d.min()); hi=max(hi,d.max())
print('2026Q2 union',lo,hi,1/math.sqrt(2))
# 2026 Q1 numeric check for a=2
for a in [1.5,2,2.5,3]:
    xs=np.linspace(1e-6,1-1e-9,400001); g=xs*np.log(a/xs)
    print('a',a,'g max',g.max(),'a/e',a/math.e,'log a',math.log(a))
