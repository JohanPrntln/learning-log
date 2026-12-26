valor_almuerzo = float(input("Ingresa el valor del almuerzo: "))
personas = int(input("Ingresa las personas para calcular de a cuanto le toca a cada uno para pagar el almuerzo: "))

print(f"En total a cada persona le tocaria pagar: ${valor_almuerzo // personas}")