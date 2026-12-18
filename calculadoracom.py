def datos():
    numeros=input("Ingresa los numeros a operar (separados por coma): ")
    return map(float, numeros.split(","))


def suma(datos):
    resultado=0
    for s in datos():
        resultado += s
    return (resultado)


def resta(datos):
    resultado=0
    for r in datos():
        resultado -= r
    return resultado 


def multiplicacion(datos):
    result = 1
    for n in datos():
        result *= n
    return result


if __name__ == "__main__":
    numero=int(input("Ingrese un numero: "))
    if numero == 1:
        datos()
        resultado_s=suma(datos())
        print(f"El resultado de la suma es: {resultado_s}")
    elif numero == 2:
        datos()
        resultado_r=resta(datos())
        print(f"El resultado de la resta es: {resultado_r}")
    elif numero == 3:
        datos()
        resultado_m=multiplicacion(datos())
        print(f"El resultado de la multiplicación es: {resultado_m}")