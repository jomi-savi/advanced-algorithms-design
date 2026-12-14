from math import hypot, sqrt

EPS = 1e-9

def distancia(a, b):
    return hypot(b[0]-a[0], b[1]-a[1])

def orientacion(a,b,c):
    v=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    return 0 if abs(v)<=EPS else (1 if v>0 else -1)

def en_segmento(a,b,p):
    return orientacion(a,b,p)==0 and all(min(a[i],b[i])-EPS<=p[i]<=max(a[i],b[i])+EPS for i in range(2))

def interseccion(a,b,c,d):
    o1,o2,o3,o4=orientacion(a,b,c),orientacion(a,b,d),orientacion(c,d,a),orientacion(c,d,b)
    return (o1*o2<0 and o3*o4<0) or any((en_segmento(a,b,c),en_segmento(a,b,d),en_segmento(c,d,a),en_segmento(c,d,b)))

def lados(pol):
    return zip(pol,pol[1:]+pol[:1])

def dentro(p,pol):
    interior=False
    for a,b in lados(pol):
        if en_segmento(a,b,p): return True
        if (a[1]>p[1]) != (b[1]>p[1]):
            x=a[0]+(p[1]-a[1])*(b[0]-a[0])/(b[1]-a[1])
            if p[0]<x: interior=not interior
    return interior

def segmento_valido(a,b,poligonos):
    return not any(dentro(a,p) or dentro(b,p) or any(interseccion(a,b,c,d) for c,d in lados(p)) for p in poligonos)

def longitud_circulo(a,b,centro,radio):
    dx,dy=b[0]-a[0],b[1]-a[1]
    x,y=a[0]-centro[0],a[1]-centro[1]
    A=dx*dx+dy*dy
    if A==0: return 0.0
    B=2*(x*dx+y*dy); C=x*x+y*y-radio*radio
    disc=B*B-4*A*C
    if disc<=0: return 0.0
    lo=max(0,(-B-sqrt(disc))/(2*A)); hi=min(1,(-B+sqrt(disc))/(2*A))
    return max(0,hi-lo)*sqrt(A)
