import secrets
import string

def generar_contraseña(longitud=12, simbolos=True):
    if longitud < 8:
        raise ValueError("La contraseña debe tener al menos 8 caracteres.")

    letras = string.ascii_letters
    numeros = string.digits
    chars_simbolos = string.punctuation if simbolos else ""

    caracteres = letras + numeros + chars_simbolos

    # Garantizar complejidad mínima
    contraseña = [
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.digits)
    ]

    if simbolos:
        contraseña.append(secrets.choice(string.punctuation))

    # Rellenar el resto
    contraseña += [secrets.choice(caracteres) for _ in range(longitud - len(contraseña))]

    # Mezclar de forma segura
    secrets.SystemRandom().shuffle(contraseña)

    return ''.join(contraseña)


def evaluar_fortaleza(password):
    pool = 0

    if any(c.islower() for c in password): pool += 26
    if any(c.isupper() for c in password): pool += 26
    if any(c.isdigit() for c in password): pool += 10
    if any(c in string.punctuation for c in password): pool += 32

    entropia = len(password) * (pool.bit_length())

    if entropia < 50:
        return "Débil"
    elif entropia < 80:
        return "Media"
    else:
        return "Fuerte"


if __name__ == "__main__":
    longitud = int(input("Longitud: "))
    usar_simbolos = input("¿Incluir símbolos? (s/n): ").lower() == "s"

    pwd = generar_contraseña(longitud, usar_simbolos)

    print("\nContraseña generada:")
    print(pwd)
    print("Fortaleza:", evaluar_fortaleza(pwd))
