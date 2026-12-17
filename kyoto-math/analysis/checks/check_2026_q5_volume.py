import numpy as np, sympy as sp, math
x,a=sp.symbols('x a',positive=True)
half=sp.integrate(sp.sin(x+a)**2,(x,0,a))+sp.integrate(sp.sin(x+a)**2-sp.sin(x-a)**2,(x,a,sp.pi/2))
Vf=sp.simplify(2*sp.pi*half)
print('V(a) for a<=pi/2:',Vf, sp.simplify(sp.expand_trig(Vf)))
def V(av):
    xs=np.linspace(-math.pi/2,math.pi/2,400001)
    lo=np.sin(xs-av); hi=np.sin(xs+av)
    R2=np.where((lo<=0)&(hi>=0), np.maximum(lo**2,hi**2), np.abs(hi**2-lo**2))
    return math.pi*np.trapezoid(R2,xs)
for av in [0.3,0.7,math.pi/4,1.2,math.pi/2]:
    print('a=%.4f num=%.6f formula=%.6f num(pi-a)=%.6f'%(av,V(av),float(Vf.subs(a,av)),V(math.pi-av)))
