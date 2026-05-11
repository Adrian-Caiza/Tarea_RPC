import grpc
from concurrent import futures

import temperaturas_pb2
import temperaturas_pb2_grpc

class TemperaturasServidor(
    temperaturas_pb2_grpc.ConversorTemperaturaServicer
):
    def CelsiusAFahrenheit(self, request, context):
        resultado = (request.a * 9/5) + 32

        return temperaturas_pb2.Resultado(
            resultado = resultado
        )
    def FahrenheitACelsius(self, request, context):
        resultado = (request.a - 32) * 5/9

        return temperaturas_pb2.Resultado(
            resultado = resultado
        )
    
# SERVIDOR gRPC

servidor = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

temperaturas_pb2_grpc.add_ConversorTemperaturaServicer_to_server(
    TemperaturasServidor(),
    servidor
    
)

servidor.add_insecure_port("[::]:5001")

servidor.start()

print("Servidor GRPC ejecutandose . . .")

servidor.wait_for_termination()

    