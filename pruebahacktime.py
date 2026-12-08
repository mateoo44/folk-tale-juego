print("bienvenido a la trivia...")
input("presiona enter para continuar...")

puntos = 0

estalisto = input("estas listo para jugar? (y/n)")

if estalisto == "n":
    print("te pierdes de un muy buen juego")
if estalisto == "y":
    print("comencemos...")
    print("pregunta 1: ¿cual es la capital de francia?")
    print("a) madrid")
    print("b) parís")
    print("c) roma")
    r1 = input("respuesta: ")
if r1 == "b":
    print("correcto!")
    puntos += 1
else:
    print("incorrecto, la respuesta correcta es b) parís")

input("presiona enter para continuar...")

print("pregunta 2: ¿cual es la capital de españa?")
print("a) madrid")
print("b) buenos aires")
print("c) roma")
r2 = input("respuesta: ")


if r2 == "a":
    print("correcto!")
    puntos += 1
else:
    print("incorrecto, la respuesta correcta es a) madrid")
    
input("presiona enter para continuar...")

print("pregunta 3: ¿cual es la capital de guayana francesa?")
print("a) paramaribo")
print("b) caracas")
print("c) washintong")
r3 = input("respuesta: ")

if r3 == "a":
    print("correcto!")
    puntos += 1
else:
    print("incorrecto, la respuesta correcta es a) paramaribo")
    
input("presiona enter para continuar... cuanto sabes de matematica?...")

print("pregunta 4:cuanto es la raiz cuadrada de 16?")
print("a) 4")
print("b) 8")
print("c) 2")
r4 = input("respuesta: ")

if r4 == "a":
    print("correcto!")
    puntos += 1
else:
    print("incorrecto, la respuesta correcta es a) 4")
    
input("presiona enter para continuar...ultima pregunta...")

print("pregunta 5: ¿cuanto es 15 - 3 * 4 + 2?")
print("a) 5")
print("b) 11")
print("c) 9")
r5 = input("respuesta: ")
if r5 == "a":
    print("correcto!")
    puntos += 1
else:
    print("incorrecto, la respuesta correcta es a) 5")
    
print("tu puntaje final es: ", puntos, "de 5")
print("gracias por jugar, hasta la proxima!")   


    
