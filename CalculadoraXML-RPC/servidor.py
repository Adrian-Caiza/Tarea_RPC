from xmlrpc.server import SimpleXMLRPCServer

def sumar(a, b):
    return a + b
def restar(a, b):
    return a - b
def multiplicar(a, b):
    return a * b
def dividir(a, b):
    if b == 0:
        return "Error: No se puede dividir por cero"
    return a / b

servidor = SimpleXMLRPCServer(("localhost", 8000))

print("Servidor XML-RPC en ejecución . . .")
servidor.register_function(sumar, "sumar")
servidor.register_function(restar, "restar")
servidor.register_function(multiplicar, "multiplicar")
servidor.register_function(dividir, "dividir")

servidor.serve_forever()

