
def validar(nombre, precio, stock):
    if not nombre.strip():
        return 'El nombre es obligatorio !!!!'
    try:
        if float(precio) < 0:
            return 'El precio no puede ser negativo O.o'
    except ValueError:
        return 'Precio invalido'
    try:
        if int(stock) < 0:
            return 'El stock no puede ser negativo ^_^ '
    except ValueError:
        return 'Stock invalido'
    return None