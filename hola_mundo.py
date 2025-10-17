"""
nombre = "carlos" 
EDAD = 17
ESTATURA = 1.75
VERDAD = True
print("hola mi nombr es ", nombre)
print("tengo ", EDAD, " años")

nombre = input("ingresa tu nombre: ")
print("hola ," + nombre + "!")
"""

n1 = int(input("ingresa un numero: "))
n2 = int(input("ingresa otro numero: "))
suma = n1 + n2
resta = n1 - n2
multtiplicacin = n1 * n2
division = n1 / n2  
print("la suma de ", n1, " + ", n2, " es igual a ", suma)
print("la suma2 de ", n1, " + ", n2, " es igual a ", resta)
print("la suma3 de ", n1, " + ", n2, " es igual a ", multtiplicacin)
print("la suma4 de ", n1, " + ", n2, " es igual a ", division)
print("la suma de {} + {} es igual a {}".format(n1, n2, suma))
