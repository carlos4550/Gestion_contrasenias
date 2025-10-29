import random
import string

'''
def generar_contraseña(longitud=16, uso_simbolos=True):
    caracteres = string.ascii_letters + string.digits
    if uso_simbolos:
        caracteres += "!@#$%^&*()"
    return ''.join(random.choice(caracteres) for _ in range(longitud))

print(f"Contraseña creada: {generar_contraseña()}")
'''
def generar_contrasenia(password,longitud=16, uso_simbolos=True):
    caracteres = string.ascii_letters + string.digits
    if uso_simbolos:
        caracteres += "!@#$%^&*()"
    return password + ''.join(random.choice(caracteres) for _ in range(longitud))

contrasenia = input(f"Introduce por favor las letras para el password: ")
print(f"Contraseña creada: {generar_contrasenia(contrasenia)}")