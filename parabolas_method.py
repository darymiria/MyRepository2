from prettytable import PrettyTable
table = PrettyTable()
table.field_names = ['k', 'x1, f(x1)', 'x2, f(x2)', 'x3, f(x3)', '~x~, f(~x~)', 'xk - xk-1']
table.float_format = '.2'
def f(x):
    func = x**2 - 3*x + 1
    return func
eps = 0.1
X = []
print("Ввод граничных точек отрезка [a, b]:")
a = float(input())
b = float(input())
k = 0
x1 = -1.4
x2 = 2
x3 = 4.5
if f(x1) >= f(x2) < f(x3) or f(x1) > f(x2) <= f(x3):
    a1=(f(x2)-f(x1))/(x2-x1) 
    a2=1/(x3-x2)*((f(x3)-f(x1))/(x3-x1)-(f(x2)-f(x1))/(x2-x1))
    xtil = 0.5*(x1 + x2 - (a1/a2))
    X.insert(k, xtil)
    table.add_row([k, x1, x2, x3, xtil, '-'])
    table.add_row(['',"%.4f" %f(x1),"%.4f" %f(x2),"%.4f" %f(x3),"%.4f" %f(xtil), ''])
    while True:
        if x1 < X[k] < x2:
            if f(x2) < f(X[k]):
                x1 = X[k]
                k += 1
            if f(x2) > f(X[k]):
                x3 = x2
                x2 = X[k]
                k += 1
        elif x1 < x2 < X[k] < x3:
            if f(x2) > f(X[k]):
                x1 = x2
                x2 = X[k]
                k += 1
            if f(x2) < f(X[k]):
                x3 = X[k]
                k += 1
        elif X[k] == x2:
            x2 = (x1 + x2)/2
            k += 1
        elif f(x2) == f(X[k]):
            if x1 < X[k] < x2 < x3:
                x3 = x2
                x2 = X[k]
                k += 1
            if x1 < x2 < X[k] < x3:
                x1 = x2
                x2 = X[k]
                k += 1
        a1=(f(x2)-f(x1))/(x2-x1) 
        a2=1/(x3-x2)*((f(x3)-f(x1))/(x3-x1)-(f(x2)-f(x1))/(x2-x1))
        xtil1 = 0.5*(x1 + x2 - (a1/a2))
        X.insert(k, xtil1)
        table.add_row([k, x1, x2, x3, X[k], abs(X[k] - X[k - 1])])
        table.add_row(['',"%.4f" %f(x1),"%.4f" %f(x2),"%.4f" %f(x3),"%.4f" %f(X[k]), ''])
        if abs(X[k] - X[k - 1]) <= eps:
            xmin = X[k]
            break
        else:
            k += 1
    print(table)
    print('Точка минимума:',"%.2f" %xmin)
    print('Значение функции в точке минимума:',"%.4f" %f(xmin))
else:
    print('Необходимо выбрать другие точки x1, x2, x3')
