def eliminar_duplicados(array):
    return list(set(array))
print(eliminar_duplicados([1, 2, 2, 3, 4, 4, 5])) 
print(eliminar_duplicados([]))
print(eliminar_duplicados([7, 7, 7, 7]))