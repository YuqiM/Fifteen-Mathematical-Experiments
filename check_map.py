import sympy as s
x,y,z=s.symbols('x y z')
h=1+x*y
b=4+3*x*y
F=s.Matrix([h**3*z+y**2*h*b, y+3*x*h**2*z+3*x*y**2*b, 2*x-3*x**2*y-x**3*z])
assert s.expand(F.jacobian([x,y,z]).det())==-2
for t in [0,1,-1]:
    P={x:t,y:-3*s.Rational(t,2),z:s.Rational(27*t*t-1,4)}
    assert F.subs(P)==s.Matrix([-s.Rational(1,4),0,0])
print('Jacobian determinant and three distinct preimages checked exactly.')
