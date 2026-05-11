import xmlrpc.client

servidor = xmlrpc.client.ServerProxy("http://localhost:8000/")

while True:
    print("Conversor de Temperatura XML-RPC")
    print("1. Celsius a Fahrenheit")
    print("2. Fahrenheit a Celsius")
    print("3. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        num1 = float(input("Ingrese la temperatura en Celsius: "))
        resultado = servidor.CelsiusAFahrenheit(num1)
        print("Resultado:", resultado)
    elif opcion == "2":
        num1 = float(input("Ingrese la temperatura en Fahrenheit: "))
        resultado = servidor.FahrenheitACelsius(num1)
        print("Resultado:", resultado)
    elif opcion == "3":
        print("Saliendo del sistema...")
        break
    else:
        print("Opción inválida. Por favor, seleccione una opción válida.")

        