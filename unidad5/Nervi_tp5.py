# #ejercicio 1
# nota_mayor = 0
# nota_menor = 10
# promedio = 0
# notas = [4.5, 3.0, 2.5, 4.0, 5.0,8.0, 9.5, 10.0, 6.0, 7.5]
# for i in range(len(notas)):
#     print(f"Nota {i+1}: {notas[i]}") #imprime cada nota con su número correspondiente
# for i in range(len(notas)): #suma todas las notas para luego calcular el promedio
#     promedio = promedio + notas[i]
# promedio = promedio / len(notas)
# print(f"El promedio de las notas es: {promedio:0.2f}") #imprime el promedio con dos decimales
# for i in range(len(notas)): #compara cada nota con la nota mayor y menor para encontrar la nota mayor y menor
#     if notas[i] > nota_mayor:
#         nota_mayor = notas[i]
#     if notas[i] < nota_menor:
#         nota_menor = notas[i]
# print(f"La nota mayor es: {nota_mayor}") #imprimimos las notas mayor y menor
# print(f"La nota menor es: {nota_menor}")

# #ejercicio2
# lista = []
# for i in range(5):
#     producto = input("Ingrese el nombre del producto: ")
#     lista.append(producto) #agrega el producto a la lista
# print("Los productos ingresados son: ")
# lista.sort() #ordena la lista alfabéticamente
# for i in range(len(lista)):
#     print(f"{i+1}. {lista[i]}") #imprime cada producto con su número correspondiente
# producto=input("que producto desea eliminar: ")
# if producto in lista: #nos aseguramos de que el producto se encuentra en la lista antes de eliminarlo
#     lista.remove(producto)
#     print(f"El producto '{producto}' ha sido eliminado.")
# else:
#     print(f"El producto '{producto}' no se encuentra en la lista.") #si el producto no se encuentra en la lista, se muestra un mensaje indicando que no se pudo eliminar
# print(f"Los productos restantes son: ") #imprime la lista de productos restantes
# for i in range(len(lista)):
#     print(f"{i+1}. {lista[i]}") #imprimimos la lista actuializada con los productos restantes
    
# #ejercicio3
# numeros = [1,2,6,4,76,43,98,12,11,49,99,21,22,31,100]
# pares = []
# impares = []
# for i in range(len(numeros)):
#     if numeros[i] % 2 == 0: #si el número es par, se imprime
#         pares.append(numeros[i])
#     else: #si el número es impar, se imprime
#         impares.append(numeros[i])
# print(f"La lista de numeros pares tiene {len(pares)} numeros") #imprime la cantidad de números pares
# print(f"La lista de numeros impares tiene {len(impares)} numeros") #imprime la cantidad de números impares

#ejercicio4

# datos = [1,3,5,3,7,1,9,5,3]
# datos_unicos = [] #creamos una lista vacía para almacenar los datos únicos
# for i in range(len(datos)):
#     if datos[i] not in datos_unicos: #si el dato no se encuentra en la lista de datos únicos, se agrega a la lista
#         datos_unicos.append(datos[i])
# print(f"Los datos únicos son: {datos_unicos}")

# #ejercicio5
# alumnos_presentes = ["Juan", "María", "Pedro", "Ana", "Luis","Santiago", "Lucía", "Marta"]
# while True:
#     print("1.agregar alumno")
#     print("2.eliminar alumno")
#     print("3.salir")
#     opcion = input("Seleccione una opción: ")
#     while opcion not in ["1", "2", "3"]: #validamos que la opción ingresada sea válida
#         print("Opción inválida. Por favor, seleccione una opción válida.")
#         opcion = input("Seleccione una opción: ")
#     if opcion == "1":
#         alumno = input("Ingrese el nombre del alumno a agregar: ")
#         alumno = alumno.capitalize() #capitalizamos el nombre del alumno para que coincida con el formato de la lista
#         if alumno in alumnos_presentes: #validamos que el alumno no se encuentre ya en la lista antes de agregarlo
#             print(f"El alumno '{alumno}' ya se encuentra en la lista.")
#         else:
#             alumnos_presentes.append(alumno)
#             print(f"El alumno '{alumno}' ha sido agregado.")
#     elif opcion == "2":
#         alumno = input("Ingrese el nombre del alumno a eliminar: ")
#         alumno = alumno.capitalize() 
#         if alumno in alumnos_presentes: #validamos que el alumno se encuentre en la lista antes de eliminarlo
#             alumnos_presentes.remove(alumno)
#             print(f"El alumno '{alumno}' ha sido eliminado.")
#         else:
#             print(f"El alumno '{alumno}' no se encuentra en la lista.")
#     elif opcion == "3":
#         print("Saliendo del programa...")
#         break
# print("Los alumnos presentes son: ")
# for i in range(len(alumnos_presentes)):
#     print(f"{i+1}. {alumnos_presentes[i]}") #imprimimos la lista actualizada de alumnos presentes 

# #ejercicio6
# lista = [1,2,3,4,5,6,7]
# lista = [lista[-1]] + lista[:-1]

# print(lista)

#ejercicio7
# maximaPromedios = 0
# minimaPromedios = 0
# temperaturas = [
#     [12.9,22.1],
#     [15.2,25.8],
#     [18.5,28.3],
#     [20.1,30.2],
#     [16.7,26.9],
#     [14.3,24.6],
#     [13.8,23.4]
     
# ]
# for i in range(len(temperaturas)):
#     maximaPromedios += temperaturas[i][1] #suma las temperaturas máximas para luego calcular el promedio
#     minimaPromedios += temperaturas[i][0] #suma las temperaturas mínimas para luego calcular el promedio
# maximaPromedios = maximaPromedios / len(temperaturas) #calcula el promedio de las temperaturas máximas
# minimaPromedios = minimaPromedios / len(temperaturas) #calcula el promedio de las temperaturas mínimas
# print(f"El promedio de las temperaturas máximas es: {maximaPromedios:0.2f}") #imprime el promedio de las temperaturas máximas
# print(f"El promedio de las temperaturas mínimas es: {minimaPromedios:0.2f}") #imprime el promedio de las temperaturas mínimas 

#jercicio8

# notas_alumnos = [
#     [4.5, 3.0, 2.5],
#     [8.0, 9.5, 10.0],
#     [7.0, 8.5, 9.0],
#     [6.0, 7.5, 8.0],
#     [4.0, 5.5, 6.0]
# ]
# for i in range(len(notas_alumnos)):
#     promedio = 0
#     for j in range(len(notas_alumnos[i])):
#         promedio += notas_alumnos[i][j] #suma las notas de cada alumno para luego calcular el promedio
#     promedio = promedio / len(notas_alumnos[i]) #calcula el promedio de las notas de cada alumno
#     print(f"El promedio de notas del alumno {i+1} es: {promedio:0.2f}") #imprime el promedio de notas de cada alumno
# for j in range(len(notas_alumnos[0])):
#     promedio = 0
#     for i in range(len(notas_alumnos)):
#         promedio += notas_alumnos[i][j] #suma las notas de cada materia para luego calcular el promedio
#     promedio = promedio / len(notas_alumnos) #calcula el promedio de las notas de cada materia
#     print(f"El promedio de notas de la materia {j+1} es: {promedio:0.2f}") #imprime el promedio de notas de cada materia
    
#ejercicio9
# turno = 0
# tateti = [
#     ["-", "-", "-"],
#     ["-", "-", "-"],
#     ["-", "-", "-"]
# ]
# for i in range(len(tateti)):
#     for j in range(len(tateti[i])):
#         print(tateti[i][j], end=" ") #imprime el tablero de tateti con espacios entre cada elemento
#     print() #imprime una nueva línea después de cada fila del tablero
# while turno < 8: #el juego se desarrolla en 8 turnos, ya que el máximo número de movimientos en un juego de tateti es de 9, y cada jugador hace un movimiento por turno
#     print(f"Turno {turno+1}:") #imprime el número del turno actual
#     fila = int(input("Ingrese la fila (0, 1 o 2): "))
#     columna = int(input("Ingrese la columna (0, 1 o 2): "))
#     if tateti[fila][columna] == "-": #validamos que la posición ingresada esté vacía antes de colocar la ficha
#         tateti[fila][columna] = "X" #colocamos la ficha en la posición ingresada
#     else:
#        while tateti[fila][columna] != "-": #si la posición ingresada no está vacía, se solicita al usuario que ingrese una posición válida
#             print("La posición ingresada ya está ocupada. Por favor, ingrese una posición válida.")
#             fila = int(input("Ingrese la fila (0, 1 o 2): "))
#             columna = int(input("Ingrese la columna (0, 1 o 2): "))
#        tateti[fila][columna] = "X" #colocamos la ficha en la posición ingresada
#     turno += 1 #incrementamos el número de turno después de que el primer jugador hace su movimiento
#     for i in range(len(tateti)):
#         for j in range(len(tateti[i])):
#             print(tateti[i][j], end=" ") #imprime el tablero de tateti actualizado con espacios entre cada elemento
#         print() #imprime una nueva línea después de cada fila del tablero
#     print(f"Turno {turno+1}:") #imprime el número del turno actual
#     fila = int(input("Ingrese la fila (0, 1 o 2) "))
#     columna = int(input("Ingrese la columna (0, 1 o 2) "))
#     if tateti[fila][columna] == "-": #validamos que la posición ingresada esté vacía antes de colocar la ficha
#         tateti[fila][columna] = "O" #colocamos la ficha en la posición ingresada
#     else:
#        while tateti[fila][columna] != "-": #si la posición ingresada no está vacía, se solicita al usuario que ingrese una posición válida hasta que se ingrese una posición vacía
#             print("La posición ya está ocupada. Por favor, ingrese una posición válida.")
#             fila = int(input("Ingrese la fila (0, 1 o 2) "))
#             columna = int(input("Ingrese la columna (0, 1 o 2) "))
#        tateti[fila][columna] = "O" #colocamos la ficha en la posición ingresada
#     turno += 1 #incrementamos el número de turno después de que el segundo jugador hace su movimiento
#     for i in range(len(tateti)):
#         for j in range(len(tateti[i])):
#             print(tateti[i][j], end=" ") #imprime el tablero de tateti actualizado con espacios entre cada elemento
#         print() #imprime una nueva línea después de cada fila del tablero
        
# NOTA EJERCICIO TATETI: No comprobamos las condiciones de victoria para cada jugador, por lo que el juego no tiene un ganador definido. El programa se limita a permitir a los jugadores colocar sus fichas en el tablero y mostrar el estado actualizado del mismo después de cada turno.
                        #No supe como conseguir dar una condición de victoria para cada jugador, ya que el juego de tateti tiene varias formas de ganar (tres en línea horizontal, vertical o diagonal), y no supe cómo implementar esa lógica en el código.
                        #se me ocurrieron algunas ideas pero eran demasiado complejas y no supe llevarlas a cabo en el codigo. Se me ocurrio hacer un conteo de las fichas de cada jugador en cada fila y columna para saber si habia colocado 3 fichas en linea, pero me parecio muy extensa y como en la consigna no se mencionaba una condicion de victoria, decidi no implementarla para no complicar demasiado el código.
                    
                    
#ejercicio10
# total_ventas1 = 0
# total_ventas2 = 0
# total_ventas3 = 0
# total_ventas4 = 0
# max = 0
# dia_mayor_ventas = 0
# total_vendido = 0
# producto_mayor_ventas = 0
 

# ventas = [
#     [0, 0, 0, 0, 0, 0, 0],
#     [0, 0, 0, 0, 0, 0, 0],
#     [0, 0, 0, 0, 0, 0, 0],
#     [0, 0, 0, 0, 0, 0, 0]
# ]
# for i in range(len(ventas)):
#     for j in range(len(ventas[i])):
#         ventas[i][j] = int(input(f"Ingrese las ventas del día {j+1} para el producto {i+1}: ")) #solicitamos al usuario que ingrese las ventas diarias para cada producto
#         if i == 0:
#             total_ventas1 += ventas[i][j] #suma las ventas del primer producto para luego calcular el total de ventas
#         elif i == 1:
#             total_ventas2 += ventas[i][j] #suma las ventas del segundo producto para luego calcular el total de ventas
#         elif i == 2:
#             total_ventas3 += ventas[i][j] #suma las ventas del tercer producto para luego calcular el total de ventas
#         elif i == 3:
#             total_ventas4 += ventas[i][j] #suma las ventas del cuarto producto para luego calcular el total de ventas
# lista_productos = [total_ventas1, total_ventas2, total_ventas3, total_ventas4] #creamos una lista con el total de ventas de cada producto para luego calcular el producto con mayores ventas
# for i in range(len(ventas[i])):
#     for j in range(len(ventas)):
#         total_vendido += ventas[j][i] #suma las ventas de cada día para luego calcular el total vendido
#         if total_vendido > max:
#             max = total_vendido #actualiza el valor máximo de ventas diarias si el total vendido en ese día es mayor que el valor máximo actual
#             dia_mayor_ventas = i + 1 #actualiza el número del día con mayores ventas
#         total_vendido = 0 #reinicia el total vendido para el siguiente día
# max = 0 #reiniciamos el valor máximo para calcular el producto con mayores ventas
# for i in range(len(lista_productos)):
#     if lista_productos[i] > max:
#         max = lista_productos[i] #actualiza el valor máximo de ventas de productos si el total de ventas de ese producto es mayor que el valor máximo actual
#         producto_mayor_ventas = i + 1 #actualiza el número del producto con mayores ventas    
# print(f"El total de ventas del producto 1 es: {total_ventas1}") #imprime el total de ventas del primer producto
# print(f"El total de ventas del producto 2 es: {total_ventas2}") #imprime el total de ventas del segundo producto
# print(f"El total de ventas del producto 3 es: {total_ventas3}") #imprime el total de ventas del tercer producto
# print(f"El total de ventas del producto 4 es: {total_ventas4}") #imprime el total de ventas del cuarto producto  
# print(f"El día con mayores ventas es el día {dia_mayor_ventas} ") #imprime el día con mayores ventas y el total de ventas en ese día
# print(f"El producto con mayores ventas es el producto {producto_mayor_ventas} ") #imprime el producto con mayores ventas y el total de ventas de ese producto


#ejercicio11

# alumnos = ["Juan", "María", "Pedro", "Ana", "Luis","Santiago", "Lucía", "Marta", "Diego", "Sofía"]
# nombre = input("Ingrese el nombre del alumno a buscar: ")
# while nombre.isalpha() == False: #validamos que el nombre ingresado solo contenga letras
#     print("El nombre ingresado no es válido. Por favor, ingrese un nombre válido.")
#     nombre = input("Ingrese el nombre del alumno a buscar: ") 
# nombre = nombre.capitalize() #capitalizamos el nombre ingresado para que coincida con el formato de la lista
# if nombre in alumnos: #validamos que el nombre ingresado se encuentre en la lista de alumnos
#     print(f"El alumno '{nombre}' se encuentra en la lista.")
#     print(f"El alumno '{nombre}' se encuentra en la posición {alumnos.index(nombre)+1} de la lista.") #imprime la posición del alumno en la lista, sumamos 1 para que la posición se muestre en formato humano (comenzando desde 1 en lugar de 0)
# else:    print(f"El alumno '{nombre}' no se encuentra en la lista.")

#ejercicio12

# lista_numeros=[]
# for i in range(8):
#     numero = int(input("Ingrese un número: "))
#     lista_numeros.append(numero) #agrega el número ingresado a la lista
# print(f"Los números ingresados son: {lista_numeros}") #imprime la lista de números ingresados
# lista_numeros.sort() #ordena la lista de números de menor a mayor
# print(f"Los números ordenados de menor a mayor son: {lista_numeros}") #imprime la lista de números ordenados de menor a mayor
# lista_numeros.sort(reverse=True) #ordena la lista de números de mayor a menor
# print(f"Los números ordenados de mayor a menor son: {lista_numeros}") #imprime la lista de números ordenados de mayor a menor

#ejercicio13

# puntajes = [450, 1200, 875, 990, 300, 1500, 640]
# puntajes.sort(reverse=True) #ordena la lista de puntajes de mayor a menor
# print(f"Los puntajes ordenados de mayor a menor son: {puntajes}") #imprime la lista de puntajes ordenados de mayor a menor
# print(f"El puntaje más alto es: {puntajes[0]} y el más bajo es: {puntajes[-1]}") #imprime el puntaje más alto y el más bajo
# print(f"El puntaje 990 se encuentra en la posición {puntajes.index(990)+1} de la lista.") #imprime la posición del puntaje 990 en la lista, sumamos 1 para que la posición se muestre en formato humano (comenzando desde 1 en lugar de 0)

