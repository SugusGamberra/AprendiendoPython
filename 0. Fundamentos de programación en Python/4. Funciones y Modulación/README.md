# 🛠️ FUNCIONES Y MODULACIÓN

## 💬 Introducción

Hasta ahora hemos escrito código que se ejecuta de arriba a abajo. Pero qué pasa si queremos repetir una misma acción un montón de veces en distintas partes de nuestro programa? Pos que no vamos a copiar y pegar el código 40 veces, para eso están las **funciones** 💅🏻

Son como mini-programas o "cajitas de herramientas" que guardan un bloque de código y lo ejecutan **solo** cuando tú las llamas.

---

## 🧩 ¿Cómo se crea una función?

Para crear (o declarar) una función en Python usamos la palabra clave `def`, seguida del nombre que le queramos dar, paréntesis `()` y dos puntos `:`.

⚠️ ¡Recuerda la indentación (el sangrado)! Todo lo que vaya dentro de la función tiene que ir un `tab` hacia la derecha. Si no sangras bien... se rompe 💀

```python
def saludar():
    print("¡Hola caracola! 🌸")
```

Si solo la declaras Python no hace nada, tienes que llamarla así abajito:

```python
saludar() #esto imprime el msj
```

---

## 📥 Parámetros y Argumentos

A las funciones les podemos pasar datos para que trabajen con ellos. Estos datos se llaman **parámetros** (cuando creas la función) y **argumentos** (cuando la llamas). Así hacemos funciones que sirvan para muchos casos:

```python
def bienvenida(nombre):
    print(f"Por fin aquí! Te estaba esperando {nombre} ;(")

bienvenida("Mario")
bienvenida("Zagara")
```

---

## 📤 Devolver valores (return)

A veces no queremos que la función imprima algo directamente (con `print`), sino que calcule un valor y nos lo devuelva para usarlo más tarde, o guardarlo en una variable. Para eso usamos `return`:

```python
def sumar(a, b):
    resultado = a + b
    return resultado #esto t devuelve el resultado y sales d la funcion

#se guarda lo q nos devuelve en una nueva varfiable
puntos_totales = sumar(150, 50)
print(f"Tienes {puntos_totales} puntos en total.")
```

> 🤍 **NOTA**: En cuanto Python lee un `return`, finaliza y sale de la función. Cualquier codigo que pongas por debajo del `return` (dentro d la misma función) se lo salta olimpicamente xd

---

## 📦 Modulación (Importar)

La modulación es simplemente dividir tu código en varios archivos (módulos) para que no te quede un script gigante e infumable. Python ya viene con un montón de módulos integrados que te salvan la vida.

Para usar un módulo, usamos la palabra `import`:

```python
import random

numero_suerte = random.randint(1, 10)
print(f"Tu número de la suerte hoy es {numero_suerte}")
```

Si creas otro archivo llamado `mis_funciones.py` en tu misma carpeta podrías hacer un `import mis_funciones` y usar todo lo que hayas programado ahí, gg easy :P

Ya con esto puedes organizar tu código like a god 🤍 En [funciones.py](/0.%20Fundamentos%20de%20programación%20en%20Python/4.%20Funciones%20y%20Modulación/funciones.py) puedes ver ejemplitos to sencillos para que juegues tú con ellos ;3