# eigen_final.py
# Casio FX-CG50 – Eigenvalores y Eigenvectores
# 2x2 exactos / 3x3 dominante (método de la potencia)
# Versión con salida más estética (ASCII)

from math import sqrt

EPS = 1e-9

# ==========================================
#   UTILIDADES DE FORMATO (ESTÉTICA)
# ==========================================

def banner_principal():
    print("\n" + "="*34)
    print("     EIGENVALORES & EIGENVECTORES    ")
    print("="*34 + "\n")

def titulo_seccion(texto):
    print("\n" + "="*34)
    print("  " + texto)
    print("="*34 + "\n")

def separador():
    print("-"*34)

def imprimir_matriz(A):
    n = len(A)
    for i in range(n):
        fila = "["
        for j in range(n):
            fila += " %7.3f" % A[i][j]
        fila += " ]"
        print(fila)

def imprimir_vector(nombre, v):
    fila = nombre + " = ["
    for i in range(len(v)):
        if i > 0:
            fila += " ,"
        fila += " %.4f" % v[i]
    fila += " ]"
    print(fila)

# ==========================================
#   UTILIDADES NUMÉRICAS
# ==========================================

def norma_vec(x):
    s = 0.0
    for i in range(len(x)):
        s += x[i]*x[i]
    return sqrt(s)

def mult_mat_vec(A, x):
    n = len(x)
    y = [0.0]*n
    for i in range(n):
        s = 0.0
        for j in range(n):
            s += A[i][j]*x[j]
        y[i] = s
    return y

# ==========================================
#   EIGEN 2x2 – VALORES Y VECTORES
# ==========================================

def eigen_2x2(A):
    a = A[0][0]; b = A[0][1]
    c = A[1][0]; d = A[1][1]

    tr = a + d
    det = a*d - b*c
    disc = tr*tr - 4.0*det

    if disc < 0:
        print("Eigenvalores complejos (no soportados).")
        return None, None

    r = sqrt(disc)
    l1 = (tr + r)/2.0
    l2 = (tr - r)/2.0

    return l1, l2

def eigenvector_2x2(A, lam):
    a = A[0][0] - lam
    b = A[0][1]
    c = A[1][0]
    d = A[1][1] - lam

    # Intentamos con la primera fila
    if abs(a) > EPS or abs(b) > EPS:
        if abs(b) > EPS:
            v = [1.0, -a/b]
        else:
            v = [0.0, 1.0]
    else:
        # Usamos la segunda fila
        if abs(d) > EPS:
            v = [1.0, -c/d]
        else:
            v = [1.0, 0.0]

    n = norma_vec(v)
    if n < EPS:
        return [0.0, 0.0]
    return [v[0]/n, v[1]/n]

def resolver_2x2():
    titulo_seccion("MATRIZ 2x2 – ENTRADA")
    A = leer_matriz(2)

    print("Matriz A:")
    imprimir_matriz(A)
    separador()

    l1, l2 = eigen_2x2(A)
    if l1 is None:
        return

    titulo_seccion("RESULTADOS 2x2")

    v1 = eigenvector_2x2(A, l1)
    v2 = eigenvector_2x2(A, l2)

    print("+-------------- λ1 --------------+")
    print("  Eigenvalor λ1 ≈ %.6f" % l1)
    imprimir_vector("  Vector propio v1", v1)
    separador()

    print("+-------------- λ2 --------------+")
    print("  Eigenvalor λ2 ≈ %.6f" % l2)
    imprimir_vector("  Vector propio v2", v2)
    separador()

# ==========================================
#   EIGEN 3x3 – DOMINANTE (POWER METHOD)
# ==========================================

def eigen_3x3(A, iteraciones):
    x = [1.0, 1.0, 1.0]

    for k in range(iteraciones):
        y = mult_mat_vec(A, x)
        n = norma_vec(y)
        if n < EPS:
            break
        x = [y[i]/n for i in range(3)]

    Ax = mult_mat_vec(A, x)
    num = Ax[0]*x[0] + Ax[1]*x[1] + Ax[2]*x[2]
    den = x[0]*x[0] + x[1]*x[1] + x[2]*x[2]
    if abs(den) < EPS:
        lam = 0.0
    else:
        lam = num/den

    return lam, x

def resolver_3x3():
    titulo_seccion("MATRIZ 3x3 – ENTRADA")
    A = leer_matriz(3)

    print("Matriz A:")
    imprimir_matriz(A)
    separador()

    print("Número de iteraciones (ej: 30):")
    it = int(input())

    titulo_seccion("RESULTADOS 3x3 DOMINANTE")

    lam, v = eigen_3x3(A, it)

    print("+-------- λ dominante --------+")
    print("  Eigenvalor λ ≈ %.6f" % lam)
    imprimir_vector("  Vector propio v", v)
    separador()

# ==========================================
#   ENTRADA DE MATRICES Y MENÚ
# ==========================================

def leer_matriz(n):
    A = []
    for i in range(n):
        fila = []
        for j in range(n):
            print("a[%d,%d]:" % (i+1, j+1))
            fila.append(float(input()))
        A.append(fila)
    return A

def menu():
    while True:
        banner_principal()
        print("1. Matriz 2x2 (valores y vectores)")
        print("2. Matriz 3x3 (λ dominante y vector)")
        print("0. Salir")
        separador()
        op = input("Opción: ")

        if op == "1":
            resolver_2x2()
            input("\n(ENTER para volver al menú) ")
        elif op == "2":
            resolver_3x3()
            input("\n(ENTER para volver al menú) ")
        elif op == "0":
            print("\nSaliendo...")
            break
        else:
            print("Opción inválida.")

# Punto de entrada
menu()
