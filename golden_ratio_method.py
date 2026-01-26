from prettytable import PrettyTable
table = PrettyTable()
table.field_names = ['k', 'a', '~a~', '~b~', 'b', 'f(a)', 'f(~a~)', 'f(~b~)', 'f(b)', 'm', 'b - a']
table.float_format = '.2'
def f(x):
    return x**2 - 3*x + 1
eps = 0.1
A = []
Atil = []
B = []
Btil = []
D = []
print("Ввод граничных точек отрезка [a, b]:")
A.insert(0, float(input()))
B.insert(0, float(input()))
l = 0.618
k = 0
D.insert(0, B[0]-A[0])
D.insert(1,l*D[0])
D.insert(2, D[0] - D[1])
Atil.insert(0, A[0] + D[2])
Btil.insert(0, B[0] - D[2])
m = min(f(A[0]), f(Atil[0]), f(Btil[0]), f(B[0]))
if D[0] < eps:
    fmin = m
    if m == f(A[0]):
        xmin = A[0]
    elif m == f(Atil[0]):
        xmin = Atil[0]
    elif m == f(Btil[0]):
        xmin = Btil[0]
    else:
        xmin = B[0]
    print(fmin, xmin)
else:
    while D[k] >= eps:
        k += 1
        D.insert(k+2, D[k] - D[k + 1])
        if m == f(A[k-1]) or m == f(Atil[k-1]):
            A.insert(k, A[k-1])
            B.insert(k, Btil[k-1])
            Btil.insert(k, Atil[k-1])
            Atil.insert(k, A[k] + D[k + 2])
        elif m == f(Btil[k-1]) or m == f(B[k-1]):
            A.insert(k, Atil[k-1])
            B.insert(k, B[k-1])
            Atil.insert(k, Btil[k-1])
            Btil.insert(k, B[k] - D[k+2])
        m = min(f(A[k]), f(Atil[k]), f(Btil[k]), f(B[k]))
        table.add_row([k, A[k], Atil[k], Btil[k], B[k],"%.4f" %f(A[k]),"%.4f" %f(Atil[k]),"%.4f" %f(Btil[k]),"%.4f" %f(B[k]),"%.4f" %m, D[k]])
fmin = m
if m == f(A[k]):
    xmin = A[k]
elif m == f(Atil[k]):
    xmin = Atil[k]
elif m == f(Btil[k]):
    xmin = Btil[k]
else:
    xmin = B[k]
print(table)
print('Точка минимума:',"%.2f" %xmin)
print('Значение функции в точке минимума:',"%.4f" %f(xmin))
