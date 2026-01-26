def f(x):
    return x**2 - 3*x + 1
print('Ввод произвольной точки x:', end='   ' )
x0 = float(input())
k = 0
dx = 0.1
count = 0
while True:
    x1 = x0 + dx
    count += 1
    if f(x1) < f(x0):
        xk = x1
        print('x', k,'=',"%.2f" %x1, sep='', end='   ')
        print('f(x', k,')=',"%.4f" %f(x1), sep='')
        k += 1
        break
    elif f(x1) >= f(x0) and count == 1:
        dx = -dx
    elif f(x1) == f(x0) and count == 3:
        print(f"[a, b] = [{x0 - dx}, {x0 + dx}]")
    else:
        dx = dx/2
while True:
    dx = 2*dx
    xk1 = xk + dx
    print('x', k,'=',"%.2f" %xk1, sep='', end='   ')
    print('f(x', k,')=',"%.4f" %f(xk1), sep='')
    if f(xk1) >= f(xk):
        a = xk - (dx/2)
        b = xk1
        break
    k += 1
    xk = xk1
print(f"[a, b] = [{a}, {b}]")
