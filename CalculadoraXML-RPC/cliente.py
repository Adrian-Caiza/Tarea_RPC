import xmlrpc.client

servidor = xmlrpc.client.ServerProxy("http://localhost:8000/")

while True:
    print("Calculadora XML-RPC")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "5":
        print("Saliendo del sistema...")
        break

    num1 = float(input("Ingrese el primer número: "))
    num2 = float(input("Ingrese el segundo número: "))

    if opcion == "1":
        resultado = servidor.sumar(num1, num2)
        print("Resultado:", resultado)
    elif opcion == "2":
        resultado = servidor.restar(num1, num2)
        print("Resultado:", resultado)
    elif opcion == "3":
        resultado = servidor.multiplicar(num1, num2)
        print("Resultado:", resultado)
    elif opcion == "4":
        resultado = servidor.dividir(num1, num2)
        print("Resultado:", resultado)
    else:
        print("Opción inválida. Por favor, seleccione una opción válida.")