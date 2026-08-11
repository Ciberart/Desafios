#Esta fue mi propuesta para los retos pero no devuelve nada.
""" def obtener_maximo(array):
    if not array:
        return None
    maximo = array[0]
    for num in array:
        if num > maximo:
            maximo = num
    return maximo
def obtener_longitud(cadena):
    contador = 0
    for letra in cadena:
        contador = contador + 1
    return contador """

#La IA analizo mi codigo y me dio esta solución.
def obtener_maximo_optimizado(array):
    # Manejo de excepciones más estructurado
    if not array:
        raise ValueError("El array no puede estar vacío")
    
    maximo = array[0]
    # Usamos slicing para no comparar el primer elemento consigo mismo inútilmente
    for num in array[1:]:
        if num > maximo:
            maximo = num
    return maximo

def obtener_longitud_optimizada(cadena):
    # Uso de operadores de asignación incrementales
    contador = 0
    for _ in cadena: # Usamos '_' porque no necesitamos el valor de la variable en sí
        contador += 1
    return contador

# Casos de prueba
print(obtener_maximo_optimizado([10, 50, 20, 5])) # 50
print(obtener_longitud_optimizada("Desarrollo")) # 10