saldo = 1000

while True:
    print("1.Consultar 2.Depositar 3.Retirar 4.Salir")
    op = input()
    if op == "1":
        print("Saldo:", saldo)
    elif op == "2":
        saldo += float(input("Monto: "))
    elif op == "3":
        retiro = float(input("Monto: "))
        if retiro <= saldo:
            saldo -= retiro
        else:
            print("Fondos insuficientes")
    elif op == "4":
        break
