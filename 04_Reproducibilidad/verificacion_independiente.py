#!/usr/bin/env python3
"""Verificaciones independientes (Claude, cierre X4.1). Métodos distintos de los scripts del paquete.

C2  Cap set n=8: enumeración exhaustiva de las C(512,3) ternas con codificación entera base 3,
    maximalidad por inclusión y distribución de violaciones al añadir un punto (control negativo).
C4  Ecuación (2.2) de Alon et al. (2026): aritmética de intervalos de mpmath (método distinto de
    la serie de Machin del paquete) y cota racional alternativa de pi por la serie BBP truncada.
C6  (a) La 'equivalencia' de verificar_matematicas.py es una identidad algebraica (se demuestra
        con fracciones exactas para todo el dominio).
    (b) Lemas 1 y 2 del anexo J en un dominio mayor (m<=2000, k<=40, todos los primos).
    (c) Ilustración finita de la reducción de Pomerance -> #728: ternas a=m+k, b=m, n=2m con
        k=floor(c log n) que satisfacen la divisibilidad y la ventana logarítmica.
Uso: python -I verificacion_independiente.py <ruta n8_size512.txt> <salida.json>
"""
import itertools, json, math, sys, time
from fractions import Fraction as F

def control_negativo(S):
    """Reproduce el control del notebook histórico: S[-1] <- -(S[0]+S[1]) mod 3.
    El notebook cuenta pares {x,y} con -(x+y) en el conjunto: cada terna colineal se detecta 3 veces."""
    T = list(S); T[-1] = tuple((-(a + b)) % 3 for a, b in zip(S[0], S[1]))
    conj = set(T); det = []
    for x, y in itertools.combinations(T, 2):
        z = tuple((-(a + b)) % 3 for a, b in zip(x, y))
        if z in conj:
            det.append(frozenset((x, y, z)))
    return {"detecciones_por_pares": len(det), "ternas_distintas": len(set(det))}

def c2(path):
    S = [tuple(json.loads(s)) for s in open(path, encoding="utf-8").read().splitlines() if s.strip()]
    assert len(S) == 512 and len(set(S)) == 512
    enc = lambda v: sum(c * 3 ** i for i, c in enumerate(v))
    # suma coordenada a coordenada mod 3 sobre enteros codificados: precomputamos tabla de dígitos
    digits = {enc(v): v for v in S}
    codes = sorted(digits)
    # enumeración exhaustiva de ternas {x,y,z}: x+y+z == 0 (mod 3) coordenada a coordenada
    import numpy as np
    t0 = time.time(); viol = 0; n = 0
    V = np.array([digits[c] for c in codes], dtype=np.int8)
    for i in range(512):
        for j in range(i + 1, 511):
            s = V[i] + V[j]                       # vector (8,)
            rest = V[j + 1:]                      # ternas i<j<k
            viol += int(np.all((rest + s) % 3 == 0, axis=1).sum())
            n += len(rest)
    t_triples = time.time() - t0
    # maximalidad y control negativo: para cada z fuera de S, número de pares {x,y} con x+y+z=0
    Sset = set(S); counts = {}
    for x, y in itertools.combinations(S, 2):
        z = tuple((-a - b) % 3 for a, b in zip(x, y))
        counts[z] = counts.get(z, 0) + 1
    outside = [z for z in itertools.product(range(3), repeat=8) if z not in Sset]
    dist = {}
    for z in outside:
        dist[counts.get(z, 0)] = dist.get(counts.get(z, 0), 0) + 1
    return {"ternas_examinadas": n, "ternas_colineales": viol, "segundos": round(t_triples, 1),
            "puntos_fuera": len(outside), "puntos_agregables": dist.get(0, 0),
            "violaciones_al_agregar_min_max": [min(counts.get(z, 0) for z in outside), max(counts.get(z, 0) for z in outside)],
            "valor_57_posible_en_control_negativo": 57 in dist,
            "control_negativo_notebook": control_negativo(S),
            "distribucion_violaciones_al_agregar": {str(k): v for k, v in sorted(dist.items())}}

def c4():
    import mpmath as mp
    out = {}
    r = 510510; N = 18 * r ** 3
    # (1) aritmética de intervalos
    # Nota: la primera ejecución dejó mp.mp.dps en 15 y mp.floor redondeó los extremos del
    # intervalo (K erróneo en 55 unidades); se fija la precisión global antes de operar.
    mp.mp.dps = 80
    mp.iv.dps = 80
    pi_iv = mp.iv.pi
    q = mp.iv.mpf(N) / pi_iv
    lo_q, hi_q = int(mp.floor(q.a)), int(mp.floor(q.b))
    assert lo_q == hi_q, "intervalo de N/pi cruza un entero"
    K = lo_q + 1                      # ceil(N/pi) (N/pi no es entero porque pi es irracional)
    marg = mp.iv.mpf(K) * pi_iv / N - 1
    out["K_intervalos"] = K
    out["margen_intervalo"] = [mp.nstr(mp.mpf(marg.a), 20), mp.nstr(mp.mpf(marg.b), 20)]
    out["margen_positivo_intervalos"] = bool(marg.a > 0)
    # (2) cota racional por BBP (serie de términos positivos: suma parcial = cota inferior,
    #     suma parcial + cola geométrica = cota superior)
    def bbp_term(k):
        return F(1, 16 ** k) * (F(4, 8 * k + 1) - F(2, 8 * k + 4) - F(1, 8 * k + 5) - F(1, 8 * k + 6))
    s = sum(bbp_term(k) for k in range(40))
    tail = F(4, 16 ** 40) * F(16, 15)   # cada término posterior < 4/16^k ; cola < 4/16^40 * 16/15
    lo, hi = s, s + tail
    Kb = -(-N * hi.denominator // hi.numerator)  # ceil(N/hi)
    Kb2 = -(-N * lo.denominator // lo.numerator)  # ceil(N/lo)
    out["K_BBP"] = [Kb, Kb2]; out["K_coinciden"] = (Kb == Kb2 == K)
    m = F(Kb) * lo / N - 1
    out["margen_inferior_BBP_positivo"] = m > 0
    out["margen_inferior_BBP"] = float(m)
    # exponente: 1 + log(u pi/(36 v)) / log(36/delta^2), delta = 101^(-2K) (cota del artículo)
    mp.mp.dps = 80
    eps = mp.log(mp.mpf(K) * mp.pi / N) / (mp.log(36) + 4 * K * mp.log(101))
    eps_exacto_delta = mp.log(mp.mpf(K) * mp.pi / N) / (mp.log(36) + 4 * (K - 1) * mp.log(101))
    out["epsilon_con_delta_101^-2K"] = mp.nstr(eps, 20)
    out["epsilon_con_delta_101^-2(K-1)"] = mp.nstr(eps_exacto_delta, 20)
    return out

def vp(n, p):
    v = 0
    while n % p == 0:
        n //= p; v += 1
    return v

def vfact(n, p):
    v = 0
    while n:
        n //= p; v += n
    return v

def primes_upto(n):
    s = bytearray([1]) * (n + 1); s[0:2] = b"\0\0"
    for i in range(2, int(n ** .5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]

def c6():
    out = {}
    # (a) identidad: N!K!/(a!b!) == C(a+b,a)/C(a+b,K) con K=a+b-N, para todo el dominio del paquete
    ident = 0
    for N in range(1, 31):
        for a in range(1, 31):
            for b in range(1, 31):
                if a + b < N:
                    continue
                K = a + b - N
                lhs = F(math.factorial(N) * math.factorial(K), math.factorial(a) * math.factorial(b))
                rhs = F(math.comb(a + b, a), math.comb(a + b, K))
                assert lhs == rhs; ident += 1
    out["identidad_algebraica_verificada_en"] = ident
    # (b) Lemas 1 y 2 en dominio ampliado
    P = primes_upto(5000); n1 = n2 = 0
    for m in range(1, 2001):
        for k in range(1, 41):
            for p in P:
                if p > m + k:
                    break
                J = max(vp(m + i, p) for i in range(1, k + 1))
                vC = vfact(m + k, p) - vfact(m, p) - vfact(k, p)
                assert vC <= J; n1 += 1
                if p > 2 * k:
                    vc = vfact(2 * m, p) - 2 * vfact(m, p)
                    assert vc >= J; n2 += 1
    out["lema1_casos"] = n1; out["lema2_casos_p>2k"] = n2
    # (c) ilustración de la reducción de Pomerance: C=1, C'=2, c=1.5
    C, Cp = 1.0, 2.0; c = (C + Cp) / 2; found = []; tested = 0
    for m in range(2, 4001):
        n = 2 * m; k = int(c * math.log(n))
        if not (C * math.log(n) < k < Cp * math.log(n)):
            continue
        tested += 1
        if math.comb(2 * m, m) % math.comb(m + k, k) == 0:
            a, b = m + k, m
            assert (math.factorial(n) * math.factorial(a + b - n)) % (math.factorial(a) * math.factorial(b)) == 0
            found.append((a, b, n))
    out["ilustracion_C1_Cp2"] = {"m_en_ventana": tested, "ternas_validas": len(found),
                                 "fraccion": round(len(found) / tested, 4), "ultimas": found[-3:]}
    return out

if __name__ == "__main__":
    t = time.time()
    res = {"C2": c2(sys.argv[1]), "C4": c4(), "C6": c6(), "segundos_total": None}
    res["segundos_total"] = round(time.time() - t, 1)
    json.dump(res, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=2, default=str)
    print(json.dumps(res, ensure_ascii=False, indent=2, default=str))
