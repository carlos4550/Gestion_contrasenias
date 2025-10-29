import random
import string

# Se pide al usuario que introduzca un nombre de usuario
usuario = input(f"Introduce el usuario: ")

# Se pide una contraseña base que servirá como punto de partida
base = input(f"Por favor introduce la contraseña: ")

# Definimos una función que generará una contraseña más segura
def generar_contrasenia(base, longitud=16, uso_simbolos=True):
    """
        Genera una contraseña basada en una contraseña inicial (base),
        añadiendo letras, números y símbolos aleatorios según las opciones.
        """

    # Se crea un conjunto inicial de caracteres que puede usar la función:
    # letras (mayúsculas y minúsculas) + dígitos del 0 al 9
    caracteres = string.ascii_letters + string.digits

    # Si se permite el uso de símbolos, se añaden a la lista de caracteres posibles
    if uso_simbolos:
        caracteres += "!@#$%^&*()"

    # Si la base es mas larga que la longitud asignada, por defecto no se puede usar y se recorta
    if len(base) > longitud:
        print(f"la longitud de la contraseña es mas larga de lo requerido")
        base = base[:longitud]

    # Verifica si no hay por lo menos alguna letra mayuscula en el recorrido de la base
    if not any(c.isupper() for c in base):
        print(f"el password tiene que tener al menos una letra mayuscula")

    # Añadira simbolos de forma aleatoria en caso de no haber en el recorrido de la base
    if uso_simbolos and not any(c in "!@#$%^&*()" for c in base):
        print(f"No hay simbolos en el password, pero tranquilo, se te añadiran")
        base += random.choice(caracteres)

    # Calculan cuantos caracteres faltan
    resto_longitud = longitud - len(base)
    password_final = base

    # Se añaden de forma aleatoria los caracteres para completar la longitud
    for _ in range(resto_longitud):
        password_final += random.choice(caracteres)


    # Finalmente, unimos todo para completar el paswword final.
    password_final = ''.join(random.sample(password_final, len(password_final)))
    return password_final

contrasenia = generar_contrasenia(base, longitud=16,uso_simbolos = True)
print(f"Usuario: {usuario}\n Password: {contrasenia}\n Usuario y contraseña creados exitosamente")