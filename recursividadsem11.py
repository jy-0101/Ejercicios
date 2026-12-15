
def suma_recursiva(lista_valores, numeros_elementos):
    if numeros_elementos == 1:
        return lista_valores[0]
    else:
        return lista_valores[numeros_elementos - 1] + \
            suma_recursiva(lista_valores, numeros_elementos - 1)

def valores_cadena(lista_valores):
    cadena = ""
    for valor in lista_valores:
        cadena = f"{cadena}{valor}\n"
    return cadena

if __name__ == "__main__":
    valores=[10, 20, 30, 40, 50]
    valores_en_cadena = valores_cadena(valores)
    suma = suma_recursiva(valores, len(valores))
    print(f"La suma de los valores del arreglo son\n{valores_en_cadena}es : {suma}")