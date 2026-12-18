

def num_vertorial(numeros):

    valor_fac= 1

    for i in range(numeros,0,-1):

        valor_fac= valor_fac * i
    return valor_fac
    
if __name__ == "__main__":
    numero_calculo=int(input("Ingrese un numero: "))
    resultado=num_vertorial(numero_calculo)
    print(f"El factorial de {numero_calculo} es : {resultado} ")


