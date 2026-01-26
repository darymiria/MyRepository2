from prettytable import PrettyTable
table = PrettyTable()
table.field_names = ['k', 'X[k], f(Xk)', 'X[k+1], f(Xk+1)', 'а(k)', 'grad(f(XK))', 'f(Xk) - f(Xk+1)']
def f(x, y):
    func = (x - 1)**2 + (y - 3)**2
    return func
def func1(x):
    f1 = 2*x - 2
    return f1
def func2(x):
    f2 = 2*x - 6
    return f2
X1 = []
X2 = []
k = 0
eps = 0.01
print('Ввод шага')
a = float(input())
print('Ввод точки X0')
X1.insert(0, float(input()))
X2.insert(0, float(input()))
gr = [func1(X1[k]), func2(X2[k])]
while True:
    X1.insert(k+1, X1[k] - (a*gr[0]))
    X2.insert(k+1, X2[k] - (a*gr[1]))
    f1 = f(X1[k+1], X2[k+1])
    f0 = f(X1[k], X2[k])
    table.add_row([k, ("%.2f" %X1[k], "%.2f" %X2[k]), ("%.2f" %X1[k+1], "%.2f" %X2[k+1]), a, ("%.4f" %gr[0],"%.4f" %gr[1] ), "%.2f" %(f0 - f1)])
    table.add_row(['',"%.4f" %f0,"%.4f" %f1,'', '', ''])
    if f1 < f0 or (gr[0] == 0 and gr[1] == 0):
        if f0 - f1 <= eps:
            xmin = (X1[k+1], X2[k+1])
            fmin = f1 
            break
        else:
            k += 1
            gr = [func1(X1[k]), func2(X2[k])]
    else:
        a = a/2
print(table)
print('Точка минимума:', xmin)
print('Значение функции в точке минимума:',"%.4f" %fmin)
