import grpc
import temperaturas_pb2
import temperaturas_pb2_grpc

cliente = grpc.insecure_channel(
    "localhost:5001"
)
stub = temperaturas_pb2_grpc.ConversorTemperaturaStub(
      cliente
)

def menu():
    print("------- MENU --------")
    print("1. Celsius a Fahrenheit")
    print("2. Fahrenheit a Celsius")
    print("3. Salir")

def pedir_numeros():
    a = int(input("Ingrese el valor de la temperatura: "))
    return a

while True:
    menu()
    opcion = input("Seleccione una opción: ")

    if opcion == "3":
        print("Saliendo del sistema...")
        break

    a = pedir_numeros()

    if opcion == "1":
            resultado = stub.CelsiusAFahrenheit(
                temperaturas_pb2.Temperatura(a=a)
            )
    elif opcion == "2":
            resultado = stub.FahrenheitACelsius(
                temperaturas_pb2.Temperatura(a=a)
            )
    else:
        print("Opción inválida")
        continue

    print("Resultado:", resultado.resultado)
        

  