from prettytable import PrettyTable
table = PrettyTable()
table.field_names = ['k', 'a', 'b', 'x1', 'x2', 'f(x1)', 'f(x2)', '(b - a)/2']
def f(x)
    func = x**2 - 3*x + 1
    return func
eps = 0.1
print("Ввод граничных точек отрезка [a, b]:")
a = float(input())
b = float(input())
k = 0
dx = 0.05
while (b-a)/2 > eps:
    x1 = (a + b - dx)/2
    x2 = (a + b + dx)/2
    table.add_row([k,"%.2f" %a,"%.2f" %b,"%.2f" %x1,"%.2f" %x2,"%.4f" %f(x1),"%.4f" %f(x2),"%.2f" %((b-a)/2)])
    if f(x1) < f(x2):
        b = x2
    else:
        a = x1
    k += 1
table.add_row([k,"%.2f" %a,"%.2f" %b,"%.2f" %x1,"%.2f" %x2,"%.4f" %f(x1),"%.4f" %f(x2),"%.2f" %((b-a)/2)])
xmin = (a + b)/2
print(table)
print('Точка минимума:',"%.2f" %xmin)
print('Значение функции в точке минимума:',"%.4f" %f(xmin))
