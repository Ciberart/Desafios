# Este fue mi codigo inicial en base a mi entendimiento del reto, pero estaba mal. 
"""
def es_palindromo_erroneo(valor):
    texto = valor
    reverso = texto[::-1]
    if texto == reverso:
        return True
    else:
        return False  """

#La IA lo analizo y dio la siguiente solución
def es_palindromo(valor):
    # Convertimos el valor a cadena y eliminamos espacios en caso de ser frases
    texto = str(valor).replace(" ", "").lower()
    # Comparamos el texto con su versión invertida
    return texto == texto[::-1]
# Casos de prueba
print(es_palindromo("radar")) # True
print(es_palindromo(12321)) # True (Manejo correcto de números)
print(es_palindromo("Hola")) # False
print(es_palindromo("Anita lava la tina")) # True (Manejo de frases con espacios)