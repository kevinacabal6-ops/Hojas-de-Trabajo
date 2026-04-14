#Kevin Alexander Acabal Ixcoy
#202506863
#13/4/2026

#Ejerccio 1
print("Nombre: Kevin Acabal", "Carnet: 202506863")
#1b
print("Hola", end=" ")
print("desde", end=" ")
print("Python")

#2
# TU CÓDIGO AQUÍ
nombre = "Kevin Acabal"
edad = 23
promedio = 8.25
activo = True

print(nombre, type(nombre).__name__)
print(edad, type(edad).__name__)
print(promedio, type(promedio).__name__)
print(activo, type(activo).__name__)

# Ejercicio 2b
# Usa asignación múltiple para crear tres variables x, y, z
# con los valores 10, 20 y 30 en una sola línea.
# Luego imprime: "x=10, y=20, z=30" usando un f-string.

# TU CÓDIGO AQUÍ 
x, y, z = 10, 20, 30

print(f"x={x}, y={y}, z={z}")

# Ejercicio 3a
# Dados a=23 y b=7, calcula e imprime:
#   - La división entera de a entre b
#   - El residuo (módulo) de a entre b
#   - a elevado a la potencia b (solo los primeros dígitos, usa f-string)

a, b = 23, 7

# TU CÓDIGO AQUÍ
print(f"División entera: {a // b}")
print(f"Residuo: {a % b}")
print(f"Potencia (primeros dígitos): {str(a ** b)[:6]}")

# Ejercicio 3b
# Usa el módulo math para calcular:
#   1. La raíz cuadrada de 144
#   2. El techo (ceil) de 7.3
#   3. El piso (floor) de 7.9
#   4. El valor de pi redondeado a 4 decimales (usa :.4f en el f-string)

import math

# TU CÓDIGO AQUÍ
import math

print(f"Raíz cuadrada de 144: {math.sqrt(144)}")
print(f"Ceil de 7.3: {math.ceil(7.3)}")
print(f"Floor de 7.9: {math.floor(7.9)}")
print(f"Pi redondeado a 4 decimales: {math.pi:.4f}")

# Ejercicio 4a
# Dada la cadena: "  fisica y matematica  "
# Aplica los métodos para:
#   1. Quitar espacios extremos
#   2. Convertir a mayúsculas
#   3. Reemplazar "Y" por "&"
# Imprime el resultado de cada paso.

cadena = "  fisica y matematica  "

# TU CÓDIGO AQUÍ
cadena = "  fisica y matematica  "

# 1. Quitar espacios extremos
sin_espacios = cadena.strip()
print(sin_espacios)

# 2. Convertir a mayúsculas
mayusculas = sin_espacios.upper()
print(mayusculas)

# 3. Reemplazar "Y" por "&"
reemplazo = mayusculas.replace("Y", "&")
print(reemplazo)

# Ejercicio 4b
# Dada la cadena: "rojo-verde-azul-amarillo"
# 1. Sepárala en una lista de colores usando split()
# 2. Une la lista con " | " usando join()
# 3. Verifica con 'in' si "verde" está en la lista (imprime True/False)

colores_str = "rojo-verde-azul-amarillo"

# TU CÓDIGO AQUÍ
colores_str = "rojo-verde-azul-amarillo"

# 1. Separar en lista
lista_colores = colores_str.split("-")
print(lista_colores)

# 2. Unir con " | "
unido = " | ".join(lista_colores)
print(unido)

# 3. Verificar si "verde" está en la lista
print("verde" in lista_colores)

# Ejercicio 5a
# Crea una lista con las materias: "Cálculo", "Física", "Programación", "Álgebra"
# Luego:
#   1. Agrega "Estadística" al final
#   2. Inserta "Química" en la posición 2
#   3. Elimina "Álgebra" de la lista
#   4. Imprime la lista final y su longitud

# TU CÓDIGO AQUÍ
# Crear lista
materias = ["Cálculo", "Física", "Programación", "Álgebra"]

# 1. Agregar al final
materias.append("Estadística")

# 2. Insertar en posición 2
materias.insert(2, "Química")

# 3. Eliminar "Álgebra"
materias.remove("Álgebra")

# 4. Imprimir lista y longitud
print(materias)
print(len(materias))

# Ejercicio 5b
# Dada la lista de notas, imprime: mínimo, máximo, suma y promedio.
# El promedio debe mostrarse con 2 decimales usando f-string :.2f

notas = [78, 92, 65, 88, 74, 95, 61, 83]

# TU CÓDIGO AQUÍ
notas = [78, 92, 65, 88, 74, 95, 61, 83]

print(f"Mínimo: {min(notas)}")
print(f"Máximo: {max(notas)}")
print(f"Suma: {sum(notas)}")
print(f"Promedio: {sum(notas)/len(notas):.2f}")

# Ejercicio 6a
# Crea un diccionario que represente un curso con las claves:
#   "nombre", "codigo", "creditos", "activo"
# Luego:
#   1. Agrega la clave "estudiantes" con el valor 35
#   2. Imprime el valor de "creditos" usando .get()
#   3. Intenta obtener la clave "salon" con valor por defecto "Sin asignar"

# TU CÓDIGO AQUÍ
# Crear diccionario
curso = {
    "nombre": "Programación",
    "codigo": "CS101",
    "creditos": 4,
    "activo": True
}

# 1. Agregar "estudiantes"
curso["estudiantes"] = 35

# 2. Imprimir "creditos" usando .get()
print(curso.get("creditos"))

# 3. Obtener "salon" con valor por defecto
print(curso.get("salon", "Sin asignar"))

# Ejercicio 6b
# Itera sobre el diccionario del ejercicio anterior e imprime
# cada clave y su valor en el formato:  clave     : valor
# (usa f-string con alineación, ej: f"{clave:12} : {valor}")

# TU CÓDIGO AQUÍ
# Diccionario (puedes usar el mismo del ejercicio anterior)
curso = {
    "nombre": "Programación",
    "codigo": "CS101",
    "creditos": 4,
    "activo": True,
    "estudiantes": 35
}

# Iterar e imprimir con formato
for clave, valor in curso.items():
    print(f"{clave:12} : {valor}")
    

    # Ejercicio 7a
# Escribe una función llamada clasificar_imc(imc) que reciba el
# Índice de Masa Corporal y retorne una cadena según esta escala:
#   < 18.5  → "Bajo peso"
#   18.5–24.9 → "Normal"
#   25–29.9 → "Sobrepeso"
#   >= 30   → "Obesidad"
#
# Pruébala con los valores: 16.0, 22.5, 27.3, 31.8

# TU CÓDIGO AQUÍ
def clasificar_imc(imc):
    if imc < 18.5:
        return "Bajo peso"
    elif imc < 25:
        return "Normal"
    elif imc < 30:
        return "Sobrepeso"
    else:
        return "Obesidad"

# Pruebas
valores = [16.0, 22.5, 27.3, 31.8]

for v in valores:
    print(f"IMC {v}: {clasificar_imc(v)}")

# Ejercicio 7b
# Usa el operador ternario para determinar si un número es par o impar.
# Pruébalo con los números 4, 7 y 0.
# Salida esperada:  4 es par  /  7 es impar  /  0 es par

# TU CÓDIGO AQUÍ
numeros = [4, 7, 0]

for n in numeros:
    resultado = "par" if n % 2 == 0 else "impar"
    print(f"{n} es {resultado}")

    # Ejercicio 8a
# Usa un for con enumerate() para imprimir la siguiente lista de planetas
# numerados desde 1.
# Salida esperada:
#   [1] Mercurio
#   [2] Venus
#   ...

planetas = ["Mercurio", "Venus", "Tierra", "Marte", "Júpiter", "Saturno", "Urano", "Neptuno"]

# TU CÓDIGO AQUÍ
planetas = ["Mercurio", "Venus", "Tierra", "Marte", "Júpiter", "Saturno", "Urano", "Neptuno"]

for i, planeta in enumerate(planetas, start=1):
    print(f"[{i}] {planeta}")
    
    # Ejercicio 8b
# Usa un ciclo while para imprimir la tabla de multiplicar del 7
# (del 7x1 hasta el 7x10).
# Formato:  7 x 1 = 7

# TU CÓDIGO AQUÍ
i = 1

while i <= 10:
    print(f"7 x {i} = {7 * i}")
    i += 1

# Ejercicio 8c — List comprehension
# En una sola línea, crea las siguientes listas y luego imprímelas:
#   1. Los cubos de los números del 1 al 8  (x³)
#   2. Los números del 1 al 30 que sean divisibles por 3 pero NO por 9

# TU CÓDIGO AQUÍ
# 1. Cubos del 1 al 8
cubos = [x**3 for x in range(1, 9)]

# 2. Números del 1 al 30 divisibles por 3 pero no por 9
filtrados = [x for x in range(1, 31) if x % 3 == 0 and x % 9 != 0]

print(cubos)
print(filtrados)

# Ejercicio 9a
# Escribe una función convertir_temperatura(grados, escala="C") que convierta:
#   - Si escala="C"  → convierte Celsius a Fahrenheit: F = C * 9/5 + 32
#   - Si escala="F"  → convierte Fahrenheit a Celsius: C = (F - 32) * 5/9
#
# Pruébala con: 100°C, 0°C, 32°F y 212°F

# TU CÓDIGO AQUÍ
def convertir_temperatura(grados, escala="C"):
    if escala == "C":
        return grados * 9/5 + 32
    else:
        return (grados - 32) * 5/9

# Pruebas
print(f"100°C → {convertir_temperatura(100, 'C')}°F")
print(f"0°C → {convertir_temperatura(0, 'C')}°F")
print(f"32°F → {convertir_temperatura(32, 'F'):.2f}°C")
print(f"212°F → {convertir_temperatura(212, 'F'):.2f}°C")

# Ejercicio 9b
# Escribe una función resumen_lista(lista) que retorne
# tres valores: (minimo, maximo, promedio).
# Úsala con: [12, 45, 7, 89, 34, 56, 23]
# Imprime los tres resultados usando desempaquetado.

# TU CÓDIGO AQUÍ
def resumen_lista(lista):
    minimo = min(lista)
    maximo = max(lista)
    promedio = sum(lista) / len(lista)
    return minimo, maximo, promedio

# Lista de prueba
datos = [12, 45, 7, 89, 34, 56, 23]

# Desempaquetado
minimo, maximo, promedio = resumen_lista(datos)

print(f"Mínimo: {minimo}")
print(f"Máximo: {maximo}")
print(f"Promedio: {promedio:.2f}")
# Ejercicio 9c — Recursión
# Escribe una función recursiva fibonacci(n) que retorne
# el n-ésimo número de la sucesión de Fibonacci.
# Casos base: fibonacci(0)=0, fibonacci(1)=1
# Caso recursivo: fibonacci(n) = fibonacci(n-1) + fibonacci(n-2)
#
# Imprime los primeros 10 números: fibonacci(0) ... fibonacci(9)

# TU CÓDIGO AQUÍ
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

# Imprime  los primeros 10 números
for i in range(10):
    print(f"fibonacci({i}) = {fibonacci(i)}")



 #Ejercicio 10a
# Escribe una función convertir_entero(valor) que intente convertir
# el parámetro a entero usando int().
#   - Si tiene éxito, retorna el entero.
#   - Si ocurre un ValueError, imprime un mensaje de error y retorna None.
#   - El bloque finally debe imprimir "[intento con: <valor>]" siempre.
#
# Pruébala con: "42", "3.14", "hola", 100

# TU CÓDIGO AQUÍ 
def convertir_entero(valor):
    try:
        return int(valor)
    except ValueError:
        print("Error: no se puede convertir a entero")
        return None
    finally:
        print(f"[intento con: {valor}]")

# Pruebas
print(convertir_entero("42"))
print(convertir_entero("3.14"))
print(convertir_entero("hola"))
print(convertir_entero(100))
