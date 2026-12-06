import secrets

longitud = int(input("¿Cuántos caracteres querés? "))

while longitud < 8:
    longitud = int(input("Ingresá al menos 8 caracteres: "))

mayusculas = input("¿Incluir mayúsculas? ").lower()
numeros = input("¿Incluir números? ").lower()
simbolos = input("¿Incluir símbolos? ").lower()

letras = "abcdefghijklmnopqrstuvwxyz"
letras_mayusculas = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
digitos = "0123456789"
signos = "!@#$%&*?"

if mayusculas == "si":
    letras = letras + letras_mayusculas

if numeros == "si":
    letras = letras + digitos

if simbolos == "si":
    letras = letras + signos

contrasena = ""

for i in range(longitud):
    contrasena = contrasena + secrets.choice(letras)

print("Tu contraseña es:", contrasena)