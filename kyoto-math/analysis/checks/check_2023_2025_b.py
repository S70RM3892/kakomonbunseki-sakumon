import sympy as sp, numpy as np, math
x=sp.symbols('x',positive=True)
print(sp.simplify(sp.integrate(sp.sqrt(x)*sp.log(x**2),(x,1,4))), sp.Rational(64,3)*sp.log(2)-sp.Rational(56,9))
X=sp.symbols('X'); print(sp.rem(X**2023-1, X**4+X**3+X**2+X+1, X))
xs=np.linspace(-1,1,200001); t=np.exp(-xs**2)+xs**2/4+1; f=t+1/t
print(f.max(), f.min(), 2.5, math.exp(-1)+1.25+1/(math.exp(-1)+1.25))
# 2025 Q3 range check
ts=np.linspace(1/math.sqrt(math.e)+1e-9, math.e, 400001)
f1=2*ts*np.log(ts)+ts; g=ts**2*np.log(ts)-1/(1+2*np.log(ts))
p=ts+g*f1
print(p.min(), -1/(9*math.sqrt(math.e)), p.max(), 3*math.e**3)
# 2025 Q5 check points on hyperbola
for th in np.linspace(-0.78,0.78,7):
    k=math.sqrt(2)/(math.sqrt(2)-2*math.cos(th)); X_,Y_=k*math.cos(th),k*math.sin(th)
    print(round((X_+math.sqrt(2))**2-Y_**2,9), round(X_,4))
# 2025 Q4 volume: P=(a+2b+3c)/4 -> det ratio
a,b,c=sp.Matrix([1,0,0]),sp.Matrix([0,1,0]),sp.Matrix([0,0,1])
P=(a+2*b+3*c)/4
print(abs(sp.Matrix.hstack(a-P,b-P,c-P).det())/abs(sp.Matrix.hstack(a,b,c).det()))
