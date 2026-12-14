def domina(a,b):
    return all(x<=y for x,y in zip(a,b)) and any(x<y for x,y in zip(a,b))

def actualizar_pareto(frente,s):
    if any(t.objetivos==s.objetivos or domina(t.objetivos,s.objetivos) for t in frente): return False
    frente[:]=[t for t in frente if not domina(s.objetivos,t.objetivos)]
    frente.append(s)
    return True
