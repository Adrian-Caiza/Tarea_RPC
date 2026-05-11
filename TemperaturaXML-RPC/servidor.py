from xmlrpc.server import SimpleXMLRPCServer

def CelsiusAFahrenheit(celsius):
    return (celsius * 9/5) + 32

def FahrenheitACelsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

servidor = SimpleXMLRPCServer(("localhost", 8000))

print("Servidor XML-RPC en ejecución . . .")
servidor.register_function(CelsiusAFahrenheit, "CelsiusAFahrenheit")
servidor.register_function(FahrenheitACelsius, "FahrenheitACelsius")

servidor.serve_forever()

    