import math
print("Welcome to Thermodynamic Cycle Calculator")
print("\n")

print("========== GLOSSARY OF SYMBOLS ==========")
print("R  = Gas constant (J/kgK)")
print("Cp = Specific heat at constant pressure (J/kgK)")
print("Cv = Specific heat at constant volume (J/kgK)")
print("k  = Adiabatic index = Cp / Cv")
print("P  = Absolute pressure (Pa)")
print("V  = Specific volume (m3/kg)")
print("T  = Absolute temperature (K)")
print("n  = Polytropic exponent")
print("C  = Polytropic specific heat (J/kgK)")
print("u  = Specific internal energy = Cv * T (J/kg)")
print("i  = Specific enthalpy = Cp * T (J/kg) [also written h]")
print("s  = Specific entropy (J/kgK)")
print("U  = Internal energy at point (J/kg)")
print("dU = Change in internal energy (J/kg)")
print("di = Change in enthalpy (J/kg)")
print("ds = Change in entropy (J/kgK)")
print("q  = Specific heat exchanged (J/kg)")
print("l  = Specific work exchanged (J/kg) [also written w]")
print("q1 = Total heat supplied to cycle (J/kg)")
print("q2 = Total heat rejected by cycle (J/kg)")
print("qc = Net heat of cycle = q1 - q2 (J/kg)")
print("lc = Net work of cycle (J/kg)")
print("eta = Thermal efficiency (%)")
print("=========================================")
print("\n")

print("NOTE: If any value is unknown, enter 0.")
print("The program will calculate it if enough other values are given.")
print("\n")

print("Enter required values :-")

R = float(input("R (in J/Kg*K)(0 if unknown): "))
Cp = float(input("Cp (0 if unknown): "))
Cv = float(input("Cv (0 if unknown): "))
m = float(input("m (No. of moles): "))
if Cp == 0:
    Cp = Cv + R
elif Cv == 0:
    Cv = Cp - R
elif R == 0:
    R = Cp - Cv

k = Cp/Cv
print("\n")

print("R: ", R)
print("Cp: ", Cp)
print("Cv: ", Cv)
print("k: ", k)
print("m: ", m)
print("\n")

print("Enter initial conditions :-")
P1 = float(input("P1 (in Pa)(0 if unknown): "))
T1 = float(input("T1 (in K)(0 if unknown): "))
V1 = float(input("V1 (in m^3/Kg)(0 if unknown): "))
if P1 == 0:
    P1 = (R * T1)/V1
elif T1 == 0:
    T1 = (P1 * V1)/R
elif V1 == 0:
    V1 = (R * T1)/P1
print("\n")

print("P1 is: ", P1)
print("T1 is: ", T1)
print("V1 is: ", V1)
print("\n")

total_processes = int(input("Enter total nummber of processes in the cycle (1-5): "))
print("Total number of processes in the cycle as chosen:", total_processes)
print("\n")
print("Choose each type of process in the cycle:")
print("1 - Isobaric Process")
print("2 - Isochoric Process")
print("3 - Isothermal Process")
print("4 - Adiabatic Process")
print("5 - Polytropic Process")
print("\n")

process_1 = int(input("Process 1 is: "))
if process_1 == 1:
    process_1 == "Isobaric Process"
    P2 = P1
    T2 = float(input("T2: "))
    V2 = (R * T2)/P2
    n = 0
    C = Cp
    V2/V1 == T2/T1
    n = 0
    l = R * (T2 - T1)
    q = Cp * (T2 - T1)
    U1 = Cv * T1
    U2 = Cv * T2
    dU1_2 = U2 - U1
    i1 = Cp * T1
    i2 = Cp * T2
    di1_2 = i2 - i1
    s1 = 0
    s2 = s1 + Cp * math.log(T2/T1)
    ds12 = s2 - s1
    
elif process_1 == 2:
    process_1 == "Isochoric Process"
    V2 = V1
    T2 = float(input("T2: "))
    P2 = (R * T2)/V2
    n = math.inf
    C = Cv
    P2/P1 == T2/T1
    l = 0
    q = Cv * (T2 - T1)
    U1 = Cv * T1
    U2 = Cv * T2
    dU1_2 = U2 - U1
    i1 = Cp * T1
    i2 = Cp * T2
    di1_2 = i2 - i1
    s1 = 0
    s2 = s1 + Cv * math.log(T2/T1)
    ds12 = s2 - s1
    
elif process_1 == 3:
    process_1 == "Isothermal Process"
    T2 = T1
    P2 = float(input("P2 (0 if unknown): "))
    V2 = float(input("V2 (0 if unknown): "))
    if P2 == 0:
        P2 = (R * T2)/V2
    elif V2 == 0:
        V2 = (R * T2)/P2
    n = 1
    C = math.inf
    P2 * V2 == P1 * V1
    l = R * T1 * math.log(V2/V1)
    q = R * T1 * math.log(V2/V1)
    U1 = Cv * T1
    U2 = Cv * T2
    dU1_2 = U2 - U1
    i1 = Cp * T1
    i2 = Cp * T2
    di1_2 = i2 - i1
    s1 = 0
    s2 = s1 + R * math.log(V2/V1)
    ds12 = s2 - s1

elif process_1 == 4:
    process_1 == "Adiabatic Process"
    T2 = float(input("T2 (0 if unknown): "))
    P2 = float(input("P2 (0 if unknown): "))
    V2 = float(input("V2 (0 if unknown): "))
    if P2 == 0 and T2 != 0:
        P2 = P1 * (T2 / T1) ** (k / (k - 1))
    if P2 == 0 and V2 != 0:
        P2 = P1 * (V1 / V2) ** k
    if V2 == 0 and T2 != 0:
        V2 = V1 * (T1 / T2) ** (1 / (k - 1))
    if V2 == 0 and P2 != 0:
        V2 = V1 * (P1 / P2) ** (1 / k)
    if T2 == 0 and P2 != 0:
        T2 = T1 * (P2 / P1) ** ((k - 1) / k)
    if T2 == 0 and V2 != 0:
        T2 = T1 * (V1 / V2) ** (k - 1)
    if V2 == 0:
        V2 = (R * T2) / P2
    if P2 == 0:
        P2 = (R * T2) / V2
    if T2 == 0:
        T2 = (P2 * V2) / R
    n = k
    C = 0
    l = Cv * (T1 - T2)
    q = 0
    U1 = Cv * T1
    U2 = Cv * T2
    dU1_2 = U2 - U1
    i1 = Cp * T1
    i2 = Cp * T2
    di1_2 = i2 - i1
    s1 = 0
    s2 = 0
    ds12 = 0
        
elif process_1 == 5:
    process_1 == "Polytropic Process"
    n = float(input("Enter n: "))
    T2 = float(input("T2 (0 if unknown): "))
    P2 = float(input("P2 (0 if unknown): "))
    V2 = float(input("V2 (0 if unknown): "))
    if P2 == 0 and T2 != 0:
        P2 = P1 * (T2/T1) ** (n/(n - 1))
    if P2 == 0 and V2 != 0:
        P2 = P1 * (V1/V2) ** n
    if V2 == 0 and T2 != 0:
        V2 = V1 * (T1/T2) ** (1/(n - 1))
    if V2 == 0 and P2 != 0:
        V2 = V1 * (P1/P2) ** (1/n)
    if T2 == 0 and P2 != 0:
        T2 = T1 * (P2/P1) ** ((n - 1)/n)
    if T2 == 0 and V2 != 0:
        T2 = T1 * (V1/V2) ** (n - 1)
    if V2 == 0:
        V2 = (R * T2) / P2
    if P2 == 0:
        P2 = (R * T2) / V2
    if T2 == 0:
        T2 = (P2 * V2) / R
    C = Cv * (n - k) / (n - 1)
    l = R * (T1 - T2) / (n - 1)
    q = C * (T2 - T1)
    U1 = Cv * T1
    U2 = Cv * T2
    dU1_2 = U2 - U1
    i1 = Cp * T1
    i2 = Cp * T2
    di1_2 = i2 - i1
    s1 = 0
    s2 = s1 + C * math.log(T2/T1)
    ds12 = s2 - s1

print("Process 1 is ", process_1)
print("\n")

print("P2 is: ", P2)
print("V2 is: ", V2)
print("T2 is: ", T2)
print("n is: ", n)
print("C is: ", C)
print("l is: ", l)
print("q is: ", q)
print("U1 is: ", U1)
print("U2 is: ", U2)
print("dU1_2 is: ", dU1_2)
print("i1 is: ", i1)
print("i2 is: ", i2)
print("di1_2 is: ", di1_2)
print("s1 is: ", s1)
print("s2 is: ", s2)
print("ds12 is: ", ds12)
qp1 = q
lp1 = l
print("\n")

process_2 = int(input("Process 2 is: "))

if process_2 == 1:
    # Isobaric Process (2 -> 3)
    P3 = P2
    T3 = float(input("T3: "))
    V3 = (R * T3) / P3
    n = 0
    C = Cp
    l = R * (T3 - T2)
    q = Cp * (T3 - T2)
    U2 = Cv * T2
    U3 = Cv * T3
    dU2_3 = U3 - U2
    i2 = Cp * T2
    i3 = Cp * T3
    di2_3 = i3 - i2
    s3 = s2 + Cp * math.log(T3 / T2)
    ds23 = s3 - s2

elif process_2 == 2:
    # Isochoric Process (2 -> 3)
    V3 = V2
    T3 = float(input("T3: "))
    P3 = (R * T3) / V3
    n = math.inf
    C = Cv
    l = 0
    q = Cv * (T3 - T2)
    U2 = Cv * T2
    U3 = Cv * T3
    dU2_3 = U3 - U2
    i2 = Cp * T2
    i3 = Cp * T3
    di2_3 = i3 - i2
    s3 = s2 + Cv * math.log(T3 / T2)
    ds23 = s3 - s2

elif process_2 == 3:
    # Isothermal Process (2 -> 3)
    T3 = T2
    P3 = float(input("P3 (0 if unknown): "))
    V3 = float(input("V3 (0 if unknown): "))
    if P3 == 0 and V3 != 0:
        P3 = (R * T3) / V3
    if V3 == 0 and P3 != 0:
        V3 = (R * T3) / P3
    n = 1
    C = math.inf
    l = R * T3 * math.log(V3 / V2)
    q = R * T3 * math.log(V3 / V2)
    U2 = Cv * T2
    U3 = Cv * T3
    dU2_3 = U3 - U2
    i2 = Cp * T2
    i3 = Cp * T3
    di2_3 = i3 - i2
    s3 = s2 + R * math.log(V3 / V2)
    ds23 = s3 - s2

elif process_2 == 4:
    # Adiabatic Process (2 -> 3)
    T3 = float(input("T3 (0 if unknown): "))
    P3 = float(input("P3 (0 if unknown): "))
    V3 = float(input("V3 (0 if unknown): "))

    if P3 == 0 and T3 != 0:
        P3 = P2 * (T3 / T2) ** (k / (k - 1))
    if P3 == 0 and V3 != 0:
        P3 = P2 * (V2 / V3) ** k
    if V3 == 0 and T3 != 0:
        V3 = V2 * (T2 / T3) ** (1 / (k - 1))
    if V3 == 0 and P3 != 0:
        V3 = V2 * (P2 / P3) ** (1 / k)
    if T3 == 0 and P3 != 0:
        T3 = T2 * (P3 / P2) ** ((k - 1) / k)
    if T3 == 0 and V3 != 0:
        T3 = T2 * (V2 / V3) ** (k - 1)

    if V3 == 0:
        V3 = (R * T3) / P3
    if P3 == 0:
        P3 = (R * T3) / V3
    if T3 == 0:
        T3 = (P3 * V3) / R

    n = k
    C = 0
    l = Cv * (T2 - T3)
    q = 0
    U2 = Cv * T2
    U3 = Cv * T3
    dU2_3 = U3 - U2
    i2 = Cp * T2
    i3 = Cp * T3
    di2_3 = i3 - i2
    s3 = s2
    ds23 = 0

elif process_2 == 5:
    # Polytropic Process (2 -> 3)
    n = float(input("Enter n: "))
    T3 = float(input("T3 (0 if unknown): "))
    P3 = float(input("P3 (0 if unknown): "))
    V3 = float(input("V3 (0 if unknown): "))

    if P3 == 0 and T3 != 0:
        P3 = P2 * (T3 / T2) ** (n / (n - 1))
    if P3 == 0 and V3 != 0:
        P3 = P2 * (V2 / V3) ** n
    if V3 == 0 and T3 != 0:
        V3 = V2 * (T2 / T3) ** (1 / (n - 1))
    if V3 == 0 and P3 != 0:
        V3 = V2 * (P2 / P3) ** (1 / n)
    if T3 == 0 and P3 != 0:
        T3 = T2 * (P3 / P2) ** ((n - 1) / n)
    if T3 == 0 and V3 != 0:
        T3 = T2 * (V2 / V3) ** (n - 1)

    if V3 == 0:
        V3 = (R * T3) / P3
    if P3 == 0:
        P3 = (R * T3) / V3
    if T3 == 0:
        T3 = (P3 * V3) / R

    C = Cv * (n - k) / (n - 1)
    l = R * (T2 - T3) / (n - 1)
    q = C * (T3 - T2)
    U2 = Cv * T2
    U3 = Cv * T3
    dU2_3 = U3 - U2
    i2 = Cp * T2
    i3 = Cp * T3
    di2_3 = i3 - i2
    s3 = s2 + C * math.log(T3 / T2)
    ds23 = s3 - s2

print("Process 2 is ", process_2)
print("\n")
print("P3 is: ", P3)
print("V3 is: ", V3)
print("T3 is: ", T3)
print("n is: ", n)
print("C is: ", C)
print("l is: ", l)
print("q is: ", q)
print("U2 is: ", U2)
print("U3 is: ", U3)
print("dU2_3 is: ", dU2_3)
print("i2 is: ", i2)
print("i3 is: ", i3)
print("di2_3 is: ", di2_3)
print("s2 is: ", s2)
print("s3 is: ", s3)
print("ds23 is: ", ds23)
qp2 = q
lp2 = l
print("\n")

process_3 = int(input("Process 3 is: "))

if process_3 == 1:
    # Isobaric Process (3 -> 4)
    P4 = P3
    T4 = float(input("T4: "))
    V4 = (R * T4) / P4
    n = 0
    C = Cp
    l = R * (T4 - T3)
    q = Cp * (T4 - T3)
    U3 = Cv * T3
    U4 = Cv * T4
    dU3_4 = U4 - U3
    i3 = Cp * T3
    i4 = Cp * T4
    di3_4 = i4 - i3
    s4 = s3 + Cp * math.log(T4 / T3)
    ds34 = s4 - s3

elif process_3 == 2:
    # Isochoric Process (3 -> 4)
    V4 = V3
    T4 = float(input("T4: "))
    P4 = (R * T4) / V4
    n = math.inf
    C = Cv
    l = 0
    q = Cv * (T4 - T3)
    U3 = Cv * T3
    U4 = Cv * T4
    dU3_4 = U4 - U3
    i3 = Cp * T3
    i4 = Cp * T4
    di3_4 = i4 - i3
    s4 = s3 + Cv * math.log(T4 / T3)
    ds34 = s4 - s3

elif process_3 == 3:
    # Isothermal Process (3 -> 4)
    T4 = T3
    P4 = float(input("P4 (0 if unknown): "))
    V4 = float(input("V4 (0 if unknown): "))
    if P4 == 0 and V4 != 0:
        P4 = (R * T4) / V4
    if V4 == 0 and P4 != 0:
        V4 = (R * T4) / P4
    n = 1
    C = math.inf
    l = R * T4 * math.log(V4 / V3)
    q = R * T4 * math.log(V4 / V3)
    U3 = Cv * T3
    U4 = Cv * T4
    dU3_4 = U4 - U3
    i3 = Cp * T3
    i4 = Cp * T4
    di3_4 = i4 - i3
    s4 = s3 + R * math.log(V4 / V3)
    ds34 = s4 - s3

elif process_3 == 4:
    # Adiabatic Process (3 -> 4)
    T4 = float(input("T4 (0 if unknown): "))
    P4 = float(input("P4 (0 if unknown): "))
    V4 = float(input("V4 (0 if unknown): "))

    if P4 == 0 and T4 != 0:
        P4 = P3 * (T4 / T3) ** (k / (k - 1))
    if P4 == 0 and V4 != 0:
        P4 = P3 * (V3 / V4) ** k
    if V4 == 0 and T4 != 0:
        V4 = V3 * (T3 / T4) ** (1 / (k - 1))
    if V4 == 0 and P4 != 0:
        V4 = V3 * (P3 / P4) ** (1 / k)
    if T4 == 0 and P4 != 0:
        T4 = T3 * (P4 / P3) ** ((k - 1) / k)
    if T4 == 0 and V4 != 0:
        T4 = T3 * (V3 / V4) ** (k - 1)

    if V4 == 0:
        V4 = (R * T4) / P4
    if P4 == 0:
        P4 = (R * T4) / V4
    if T4 == 0:
        T4 = (P4 * V4) / R

    n = k
    C = 0
    l = Cv * (T3 - T4)
    q = 0
    U3 = Cv * T3
    U4 = Cv * T4
    dU3_4 = U4 - U3
    i3 = Cp * T3
    i4 = Cp * T4
    di3_4 = i4 - i3
    s4 = s3
    ds34 = 0

elif process_3 == 5:
    # Polytropic Process (3 -> 4)
    n = float(input("Enter n: "))
    T4 = float(input("T4 (0 if unknown): "))
    P4 = float(input("P4 (0 if unknown): "))
    V4 = float(input("V4 (0 if unknown): "))

    if P4 == 0 and T4 != 0:
        P4 = P3 * (T4 / T3) ** (n / (n - 1))
    if P4 == 0 and V4 != 0:
        P4 = P3 * (V3 / V4) ** n
    if V4 == 0 and T4 != 0:
        V4 = V3 * (T3 / T4) ** (1 / (n - 1))
    if V4 == 0 and P4 != 0:
        V4 = V3 * (P3 / P4) ** (1 / n)
    if T4 == 0 and P4 != 0:
        T4 = T3 * (P4 / P3) ** ((n - 1) / n)
    if T4 == 0 and V4 != 0:
        T4 = T3 * (V3 / V4) ** (n - 1)

    if V4 == 0:
        V4 = (R * T4) / P4
    if P4 == 0:
        P4 = (R * T4) / V4
    if T4 == 0:
        T4 = (P4 * V4) / R

    C = Cv * (n - k) / (n - 1)
    l = R * (T3 - T4) / (n - 1)
    q = C * (T4 - T3)
    U3 = Cv * T3
    U4 = Cv * T4
    dU3_4 = U4 - U3
    i3 = Cp * T3
    i4 = Cp * T4
    di3_4 = i4 - i3
    s4 = s3 + C * math.log(T4 / T3)
    ds34 = s4 - s3

print("Process 3 is ", process_3)
print("\n")
print("P4 is: ", P4)
print("V4 is: ", V4)
print("T4 is: ", T4)
print("n is: ", n)
print("C is: ", C)
print("l is: ", l)
print("q is: ", q)
print("U3 is: ", U3)
print("U4 is: ", U4)
print("dU3_4 is: ", dU3_4)
print("i3 is: ", i3)
print("i4 is: ", i4)
print("di3_4 is: ", di3_4)
print("s3 is: ", s3)
print("s4 is: ", s4)
print("ds34 is: ", ds34)
qp3 = q
lp3 = l
print("\n")

process_4 = int(input("Process 4 is: "))

# If 4 processes, the end of Process 4 is Point 1 (Point 5 = Point 1)
if total_processes == 4:
    P5 = P1
    V5 = V1
    T5 = T1

if process_4 == 1:
    # Isobaric Process (4 -> 5 or 4 -> 1)
    P5 = P4
    if total_processes == 5:
        T5 = float(input("T5: "))
    V5 = (R * T5) / P5
    n = 0
    C = Cp
    l = R * (T5 - T4)
    q = Cp * (T5 - T4)
    U4 = Cv * T4
    U5 = Cv * T5
    dU4_5 = U5 - U4
    i4 = Cp * T4
    i5 = Cp * T5
    di4_5 = i5 - i4
    s5 = s4 + Cp * math.log(T5 / T4)
    ds45 = s5 - s4

elif process_4 == 2:
    # Isochoric Process (4 -> 5 or 4 -> 1)
    V5 = V4
    if total_processes == 5:
        T5 = float(input("T5: "))
    P5 = (R * T5) / V5
    n = math.inf
    C = Cv
    l = 0
    q = Cv * (T5 - T4)
    U4 = Cv * T4
    U5 = Cv * T5
    dU4_5 = U5 - U4
    i4 = Cp * T4
    i5 = Cp * T5
    di4_5 = i5 - i4
    s5 = s4 + Cv * math.log(T5 / T4)
    ds45 = s5 - s4

elif process_4 == 3:
    # Isothermal Process (4 -> 5 or 4 -> 1)
    T5 = T4
    if total_processes == 5:
        P5 = float(input("P5 (0 if unknown): "))
        V5 = float(input("V5 (0 if unknown): "))
        if P5 == 0 and V5 != 0:
            P5 = (R * T5) / V5
        if V5 == 0 and P5 != 0:
            V5 = (R * T5) / P5
    n = 1
    C = math.inf
    l = R * T5 * math.log(V5 / V4)
    q = R * T5 * math.log(V5 / V4)
    U4 = Cv * T4
    U5 = Cv * T5
    dU4_5 = U5 - U4
    i4 = Cp * T4
    i5 = Cp * T5
    di4_5 = i5 - i4
    s5 = s4 + R * math.log(V5 / V4)
    ds45 = s5 - s4

elif process_4 == 4:
    # Adiabatic Process (4 -> 5 or 4 -> 1)
    if total_processes == 5:
        T5 = float(input("T5 (0 if unknown): "))
        P5 = float(input("P5 (0 if unknown): "))
        V5 = float(input("V5 (0 if unknown): "))

        if P5 == 0 and T5 != 0:
            P5 = P4 * (T5 / T4) ** (k / (k - 1))
        if P5 == 0 and V5 != 0:
            P5 = P4 * (V4 / V5) ** k
        if V5 == 0 and T5 != 0:
            V5 = V4 * (T4 / T5) ** (1 / (k - 1))
        if V5 == 0 and P5 != 0:
            V5 = V4 * (P4 / P5) ** (1 / k)
        if T5 == 0 and P5 != 0:
            T5 = T4 * (P5 / P4) ** ((k - 1) / k)
        if T5 == 0 and V5 != 0:
            T5 = T4 * (V4 / V5) ** (k - 1)

        if V5 == 0:
            V5 = (R * T5) / P5
        if P5 == 0:
            P5 = (R * T5) / V5
        if T5 == 0:
            T5 = (P5 * V5) / R

    n = k
    C = 0
    l = Cv * (T4 - T5)
    q = 0
    U4 = Cv * T4
    U5 = Cv * T5
    dU4_5 = U5 - U4
    i4 = Cp * T4
    i5 = Cp * T5
    di4_5 = i5 - i4
    s5 = s4
    ds45 = 0

elif process_4 == 5:
    # Polytropic Process (4 -> 5 or 4 -> 1)
    n = float(input("Enter n: "))
    if total_processes == 5:
        T5 = float(input("T5 (0 if unknown): "))
        P5 = float(input("P5 (0 if unknown): "))
        V5 = float(input("V5 (0 if unknown): "))

        if P5 == 0 and T5 != 0:
            P5 = P4 * (T5 / T4) ** (n / (n - 1))
        if P5 == 0 and V5 != 0:
            P5 = P4 * (V4 / V5) ** n
        if V5 == 0 and T5 != 0:
            V5 = V4 * (T4 / T5) ** (1 / (n - 1))
        if V5 == 0 and P5 != 0:
            V5 = V4 * (P4 / P5) ** (1 / n)
        if T5 == 0 and P5 != 0:
            T5 = T4 * (P5 / P4) ** ((n - 1) / n)
        if T5 == 0 and V5 != 0:
            T5 = T4 * (V4 / V5) ** (n - 1)

        if V5 == 0:
            V5 = (R * T5) / P5
        if P5 == 0:
            P5 = (R * T5) / V5
        if T5 == 0:
            T5 = (P5 * V5) / R

    C = Cv * (n - k) / (n - 1)
    l = R * (T4 - T5) / (n - 1)
    q = C * (T5 - T4)
    U4 = Cv * T4
    U5 = Cv * T5
    dU4_5 = U5 - U4
    i4 = Cp * T4
    i5 = Cp * T5
    di4_5 = i5 - i4
    s5 = s4 + C * math.log(T5 / T4)
    ds45 = s5 - s4

print("Process 4 is ", process_4)
print("\n")
print("P5 is: ", P5)
print("V5 is: ", V5)
print("T5 is: ", T5)
print("n is: ", n)
print("C is: ", C)
print("l is: ", l)
print("q is: ", q)
print("U4 is: ", U4)
print("U5 is: ", U5)
print("dU4_5 is: ", dU4_5)
print("i4 is: ", i4)
print("i5 is: ", i5)
print("di4_5 is: ", di4_5)
print("s4 is: ", s4)
print("s5 is: ", s5)
print("ds45 is: ", ds45)
qp4 = q
lp4 = l
print("\n")

# --- PROCESS 5 (ONLY IF 5 PROCESSES) ---
if total_processes == 5:

    process_5 = int(input("Process 5 is: "))

    if process_5 == 1:
        # Isobaric Process (5 -> 1)
        n = 0
        C = Cp
        l = R * (T1 - T5)
        q = Cp * (T1 - T5)
        U5 = Cv * T5
        U1 = Cv * T1
        dU5_1 = U1 - U5
        i5 = Cp * T5
        i1 = Cp * T1
        di5_1 = i1 - i5
        s1_new = s5 + Cp * math.log(T1 / T5)
        ds51 = s1_new - s5

    elif process_5 == 2:
        # Isochoric Process (5 -> 1)
        n = math.inf
        C = Cv
        l = 0
        q = Cv * (T1 - T5)
        U5 = Cv * T5
        U1 = Cv * T1
        dU5_1 = U1 - U5
        i5 = Cp * T5
        i1 = Cp * T1
        di5_1 = i1 - i5
        s1_new = s5 + Cv * math.log(T1 / T5)
        ds51 = s1_new - s5

    elif process_5 == 3:
        # Isothermal Process (5 -> 1)
        n = 1
        C = math.inf
        l = R * T1 * math.log(V1 / V5)
        q = R * T1 * math.log(V1 / V5)
        U5 = Cv * T5
        U1 = Cv * T1
        dU5_1 = U1 - U5
        i5 = Cp * T5
        i1 = Cp * T1
        di5_1 = i1 - i5
        s1_new = s5 + R * math.log(V1 / V5)
        ds51 = s1_new - s5

    elif process_5 == 4:
        # Adiabatic Process (5 -> 1)
        n = k
        C = 0
        l = Cv * (T5 - T1)
        q = 0
        U5 = Cv * T5
        U1 = Cv * T1
        dU5_1 = U1 - U5
        i5 = Cp * T5
        i1 = Cp * T1
        di5_1 = i1 - i5
        s1_new = s5
        ds51 = 0

    elif process_5 == 5:
        # Polytropic Process (5 -> 1)
        n = float(input("Enter n: "))
        C = Cv * (n - k) / (n - 1)
        l = R * (T5 - T1) / (n - 1)
        q = C * (T1 - T5)
        U5 = Cv * T5
        U1 = Cv * T1
        dU5_1 = U1 - U5
        i5 = Cp * T5
        i1 = Cp * T1
        di5_1 = i1 - i5
        s1_new = s5 + C * math.log(T1 / T5)
        ds51 = s1_new - s5

    print("Process 5 is ", process_5)
    print("\n")
    print("P1 is: ", P1)
    print("V1 is: ", V1)
    print("T1 is: ", T1)
    print("n is: ", n)
    print("C is: ", C)
    print("l is: ", l)
    print("q is: ", q)
    print("U5 is: ", U5)
    print("U1 is: ", U1)
    print("dU5_1 is: ", dU5_1)
    print("i5 is: ", i5)
    print("i1 is: ", i1)
    print("di5_1 is: ", di5_1)
    print("s5 is: ", s5)
    print("s1_new is: ", s1_new)
    print("ds51 is: ", ds51)
    qp5 = q
    lp5 = l
    print("\n")

# --- CYCLE TOTALS ---
q1 = 0
q2 = 0

if qp1 > 0:
    q1 = q1 + qp1
if qp1 < 0:
    q2 = q2 - qp1

if qp2 > 0:
    q1 = q1 + qp2
if qp2 < 0:
    q2 = q2 - qp2

if qp3 > 0:
    q1 = q1 + qp3
if qp3 < 0:
    q2 = q2 - qp3

if qp4 > 0:
    q1 = q1 + qp4
if qp4 < 0:
    q2 = q2 - qp4

if total_processes == 5:
    if qp5 > 0:
        q1 = q1 + qp5
    if qp5 < 0:
        q2 = q2 - qp5
    lc = lp1 + lp2 + lp3 + lp4 + lp5
else:
    lc = lp1 + lp2 + lp3 + lp4

qc = q1 - q2
dUc = dU1_2 + dU2_3 + dU3_4 + dU4_5
dic = di1_2 + di2_3 + di3_4 + di4_5
dSc = ds12 + ds23 + ds34 + ds45

if total_processes == 5:
    dUc = dUc + dU5_1
    dic = dic + di5_1
    dSc = dSc + ds51
    s_final = s1_new
else:
    s_final = s5

if q1 != 0:
    eta = (q1 - q2) / q1 * 100
else:
    eta = 0

print("========== CYCLE TOTALS ==========")
print("q1 (heat supplied) is: ", q1)
print("q2 (heat rejected) is: ", q2)
print("qc (net heat) is: ", qc)
print("lc (net work) is: ", lc)
print("dUc (must be 0) is: ", dUc)
print("dic (must be 0) is: ", dic)
print("dSc (must be 0) is: ", dSc)
print("Efficiency is: ", eta, "%")
print("Final entropy (must be 0) is: ", s_final)
print("\n")

from tkinter import *

window = Tk()
window.title("Thermodynamic Cycle Plots")

# Find min and max values for P, V, T, s
if total_processes == 4:
    P_min = min(P1, P2, P3, P4)
    P_max = max(P1, P2, P3, P4)
    V_min = min(V1, V2, V3, V4)
    V_max = max(V1, V2, V3, V4)
    T_min = min(T1, T2, T3, T4)
    T_max = max(T1, T2, T3, T4)
    s_min = min(s1, s2, s3, s4)
    s_max = max(s1, s2, s3, s4)
else:
    P_min = min(P1, P2, P3, P4, P5)
    P_max = max(P1, P2, P3, P4, P5)
    V_min = min(V1, V2, V3, V4, V5)
    V_max = max(V1, V2, V3, V4, V5)
    T_min = min(T1, T2, T3, T4, T5)
    T_max = max(T1, T2, T3, T4, T5)
    s_min = min(s1, s2, s3, s4, s5)
    s_max = max(s1, s2, s3, s4, s5)

# Avoid dividing by zero if a value is constant
if P_max == P_min:
    P_max = P_min + 1
if V_max == V_min:
    V_max = V_min + 1
if T_max == T_min:
    T_max = T_min + 1
if s_max == s_min:
    s_max = s_min + 1

# --- P-V DIAGRAM (Height 250 to fit screen) ---
c1 = Canvas(window, width=600, height=250, bg="white")
c1.pack()
c1.create_text(300, 15, text="P-V Diagram (P in Pa, V in m3/kg)")

# Draw axes
c1.create_line(50, 220, 550, 220, fill="black")
c1.create_line(50, 40, 50, 220, fill="black")

# Scale V to x (50..550) and P to y (220..40)
x1 = 50 + (V1 - V_min) * 500 / (V_max - V_min)
y1 = 220 - (P1 - P_min) * 180 / (P_max - P_min)
x2 = 50 + (V2 - V_min) * 500 / (V_max - V_min)
y2 = 220 - (P2 - P_min) * 180 / (P_max - P_min)
x3 = 50 + (V3 - V_min) * 500 / (V_max - V_min)
y3 = 220 - (P3 - P_min) * 180 / (P_max - P_min)
x4 = 50 + (V4 - V_min) * 500 / (V_max - V_min)
y4 = 220 - (P4 - P_min) * 180 / (P_max - P_min)

if total_processes == 4:
    c1.create_line(x1, y1, x2, y2, x3, y3, x4, y4, x1, y1, fill="blue", width=2)
    c1.create_oval(x1-3, y1-3, x1+3, y1+3, fill="red")
    c1.create_oval(x2-3, y2-3, x2+3, y2+3, fill="red")
    c1.create_oval(x3-3, y3-3, x3+3, y3+3, fill="red")
    c1.create_oval(x4-3, y4-3, x4+3, y4+3, fill="red")
    c1.create_text(x1+10, y1, text="1")
    c1.create_text(x2+10, y2, text="2")
    c1.create_text(x3+10, y3, text="3")
    c1.create_text(x4+10, y4, text="4")
else:
    x5 = 50 + (V5 - V_min) * 500 / (V_max - V_min)
    y5 = 220 - (P5 - P_min) * 180 / (P_max - P_min)
    c1.create_line(x1, y1, x2, y2, x3, y3, x4, y4, x5, y5, x1, y1, fill="blue", width=2)
    c1.create_oval(x1-3, y1-3, x1+3, y1+3, fill="red")
    c1.create_oval(x2-3, y2-3, x2+3, y2+3, fill="red")
    c1.create_oval(x3-3, y3-3, x3+3, y3+3, fill="red")
    c1.create_oval(x4-3, y4-3, x4+3, y4+3, fill="red")
    c1.create_oval(x5-3, y5-3, x5+3, y5+3, fill="red")
    c1.create_text(x1+10, y1, text="1")
    c1.create_text(x2+10, y2, text="2")
    c1.create_text(x3+10, y3, text="3")
    c1.create_text(x4+10, y4, text="4")
    c1.create_text(x5+10, y5, text="5")

# --- T-s DIAGRAM ---
c2 = Canvas(window, width=600, height=250, bg="white")
c2.pack()
c2.create_text(300, 15, text="T-s Diagram (T in K, s in J/kgK)")

# Draw axes
c2.create_line(50, 220, 550, 220, fill="black")
c2.create_line(50, 40, 50, 220, fill="black")

# Scale s to x (50..550) and T to y (220..40)
sx1 = 50 + (s1 - s_min) * 500 / (s_max - s_min)
sy1 = 220 - (T1 - T_min) * 180 / (T_max - T_min)
sx2 = 50 + (s2 - s_min) * 500 / (s_max - s_min)
sy2 = 220 - (T2 - T_min) * 180 / (T_max - T_min)
sx3 = 50 + (s3 - s_min) * 500 / (s_max - s_min)
sy3 = 220 - (T3 - T_min) * 180 / (T_max - T_min)
sx4 = 50 + (s4 - s_min) * 500 / (s_max - s_min)
sy4 = 220 - (T4 - T_min) * 180 / (T_max - T_min)

if total_processes == 4:
    c2.create_line(sx1, sy1, sx2, sy2, sx3, sy3, sx4, sy4, sx1, sy1, fill="blue", width=2)
    c2.create_oval(sx1-3, sy1-3, sx1+3, sy1+3, fill="red")
    c2.create_oval(sx2-3, sy2-3, sx2+3, sy2+3, fill="red")
    c2.create_oval(sx3-3, sy3-3, sx3+3, sy3+3, fill="red")
    c2.create_oval(sx4-3, sy4-3, sx4+3, sy4+3, fill="red")
    c2.create_text(sx1+10, sy1, text="1")
    c2.create_text(sx2+10, sy2, text="2")
    c2.create_text(sx3+10, sy3, text="3")
    c2.create_text(sx4+10, sy4, text="4")
else:
    sx5 = 50 + (s5 - s_min) * 500 / (s_max - s_min)
    sy5 = 220 - (T5 - T_min) * 180 / (T_max - T_min)
    c2.create_line(sx1, sy1, sx2, sy2, sx3, sy3, sx4, sy4, sx5, sy5, sx1, sy1, fill="blue", width=2)
    c2.create_oval(sx1-3, sy1-3, sx1+3, sy1+3, fill="red")
    c2.create_oval(sx2-3, sy2-3, sx2+3, sy2+3, fill="red")
    c2.create_oval(sx3-3, sy3-3, sx3+3, sy3+3, fill="red")
    c2.create_oval(sx4-3, sy4-3, sx4+3, sy4+3, fill="red")
    c2.create_oval(sx5-3, sy5-3, sx5+3, sy5+3, fill="red")
    c2.create_text(sx1+10, sy1, text="1")
    c2.create_text(sx2+10, sy2, text="2")
    c2.create_text(sx3+10, sy3, text="3")
    c2.create_text(sx4+10, sy4, text="4")
    c2.create_text(sx5+10, sy5, text="5")

window.mainloop()