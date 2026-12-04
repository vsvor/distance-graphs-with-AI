# The first tuple gives coefficients of a field polynomial P(g) in ascending
# order. The second and third give the numerator coefficients and denominator
# of T(g), the target inner product. Trailing zeros are intentional.
FIELDS = {
    "A": ((1,3,-10,-54,-55,19), (0,1,0,0,0), 1),
    "B": ((-12,0,0,0,1), (-1,0,-1,0), 11),
    "C": ((-29,-18,-4,2,1), (-18,-4,2,1), 29),
    "D": ((-1,-3,2,-2,-1,37), (0,1,0,0,0), 1),
    "E": ((-23,0,67,0,-70,0,27), (1471,0,-2872,0,1566,0), 527),
    "F": ((-27,0,378,0,-735,0,343), (99,0,-210,0,98,0), 9),
}
# Minimal polynomials of the scalar product t.
TARGET = {
    "A": FIELDS["A"][0], "B": (-1,2,11), "C": (-1,-2,4,18,29),
    "D": FIELDS["D"][0], "E": (-1,-1,9,17), "F": (1,-1,-9,1),
}
# Each (u,v) selects g in (u,u+1)/10^9, t in (v,v+1)/1000.
# The last point of families A and F is the hyperbolic embedding.
ROOTS = {
    "A": [(-427752822,-428),(255458004,255),(3698303496,3698)],
    "B": [(1861209718,-406)],
    "C": [(-2549608227,-393),(2855123950,350)],
    "D": [(-288770859,-289),(587890004,587)],
    "E": [(925578223,303)],
    "F": [(1179645153,-385),(816339774,286),(291348292,9097)],
}
PRIMES={"A":5,"B":5,"C":5,"D":7,"E":7,"F":11}

# In the rebased equilateral frame the generator is the edge product itself.
TARGET['H']=(1,9,14,-18,-15,41)
FIELDS['H']=(TARGET['H'],(0,1,0,0,0),1)
ROOTS['H']=[(-406908909,-407),(-153940346,-154)]
PRIMES['H']=7
pe,te,den_e=FIELDS['E']
FIELDS['I']=(pe,tuple(-x for x in te),den_e)
TARGET['I']=(1,-1,-9,17)
ROOTS['I']=[(925578223,-304)]
PRIMES['I']=7
