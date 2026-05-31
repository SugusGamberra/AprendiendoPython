# FUNCIONES Y MODULACIÓN

# funcion basica (sin parametros)
def saludar():
    print("Hola caretuco!")

# invocamos para q se ejecute y verlo:
saludar()


# funcion con parametros (le pasamos datos)
def presentar_personaje(nombre, rol):
    print(f"El personaje {nombre} ha elegido la clase: {rol}")

# aki el orden importa
presentar_personaje("Mario", "DK Tanque")
presentar_personaje("Sugus", "Sacer Healer")


# funcion q devuelve un valor con return
def calcular_dano(ataque_base, multiplicador):
    dmg_total = ataque_base * multiplicador
    return dmg_total

golpe_critico = calcular_dano(50, 2.5)
print(f"¡Has hecho {golpe_critico} puntos de daño! fua chaval xd")


# modulacion: importa cosas q ya existen o de otro lado
import random

def tirar_dado():
    resultado = random.randint(1, 20)
    print(f"Has sacado un {resultado} en el dado de 20 caras")
    
    if resultado == 20:
        print("¡CRÍTICO! boh, fieroteeee!!")
    elif resultado == 1:
        print("Pifia... palmaste colega :c")
    else:
        print("Ni tan mal, seguimos jugando.")

tirar_dado()