import random
import string

try:
    import pyperclip
    CLIPBOARD = True
except ImportError:
    CLIPBOARD = False


def generar_password(longitud=12, usar_simbolos=True):
    letras = string.ascii_letters
    numeros = string.digits
    simbolos = string.punctuation if usar_simbolos else ""

    caracteres = letras + numeros + simbolos

    if not caracteres:
        raise ValueError("No hay caracteres disponibles para generar la contraseña")

    password = "".join(random.choice(caracteres) for _ in range(longitud))
    return password


def main():
    print("🔐 GENERADOR DE CONTRASEÑAS\n")

    try:
        longitud = int(input("Longitud de la contraseña (ej: 12): "))
    except ValueError:
        print("⚠️ Valor inválido, usando 12 por defecto.")
        longitud = 12

    simbolos_input = input("¿Incluir símbolos? (s/n): ").lower()
    usar_simbolos = simbolos_input == "s"

    password = generar_password(longitud, usar_simbolos)

    print("\n🔑 Contraseña generada:")
    print(password)

    if CLIPBOARD:
        pyperclip.copy(password)
        print("\n📋 Copiada al portapapeles.")
    else:
        print("\n⚠️ pyperclip no instalado, no se pudo copiar.")


if __name__ == "__main__":
    main()