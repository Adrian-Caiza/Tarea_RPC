import grpc
import calculadora_pb2
import calculadora_pb2_grpc

cliente = grpc.insecure_channel(
    "localhost:5001"
)
stub = calculadora_pb2_grpc.CalculadoraStub(
      cliente
)

def menu():
    print("------- MENU --------")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")

def pedir_numeros():
    a = int(input("Ingrese el primer número: "))
    b = int(input("Ingrese el segundo número: "))
    return a, b

while True:
    menu()
    opcion = input("Seleccione una opción: ")

    if opcion == "5":
        print("Saliendo del sistema...")
        break

    a, b = pedir_numeros()

    if opcion == "1":
            r = stub.Sumar(
                calculadora_pb2.Operacion(a=a, b=b)
            )
    elif opcion == "2":
            r = stub.Restar(
                calculadora_pb2.Operacion(a=a, b=b)
            )    
    elif opcion == "3":
            r = stub.Multiplicar(
                calculadora_pb2.Operacion(a=a, b=b)
            )
    elif opcion == "4":
            r = stub.Dividir(
                calculadora_pb2.Operacion(a=a, b=b)
            )
    else:
        print("Opción inválida")
        continue

    print("Resultado:", r.r)
        

  