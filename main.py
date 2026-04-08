# #ejercicio1 "caja de kiosco"
# totalSinDescuento = 0
# total = 0
# nombreCliente = input("Ingrese su nombre: ")
# while nombreCliente.isalpha() == False:                           #si el nombre no es solo letras o esta vacio, se le pide que ingrese un nombre válido                 
#     print("Error, ingrese un nombre válido(solo letras)")
#     nombreCliente = input("Ingrese su nombre: ")
# cantProductos = (input(f" {nombreCliente}, cuántos productos desea comprar? ")) #se le pregunta al operador cuantos productos desea comprar
# while cantProductos.isdigit() == False or cantProductos == "0":              #si la cantidad de productos no es un número o es 0, se le pide que ingrese una cantidad válida
#     print("Error, ingrese una cantidad válida (solo números)")
#     cantProductos = (input(f" {nombreCliente}, cuántos productos desea comprar? "))  
# for i in range (1, int(cantProductos)+1):
#     precioProducto = (input(f"ingrese el precio del producto {i}: "))          #se le pregunta el precio de cada producto   
#     while precioProducto.isdigit() == False or precioProducto == "0":          #si el precio del producto no es un número o es 0, se le pide que ingrese un precio válido
#         print("Error, ingrese un precio válido (solo números)")
#         precioProducto = (input(f"ingrese el precio del producto {i}: "))
#     totalSinDescuento= int(precioProducto) + totalSinDescuento          #se va sumando el precio de cada producto al total sin descuento    
#     descuento = (input("el producto tiene descuento? (s/n) "))        #se le pregunta si el producto tiene descuento
#     while descuento.isalpha() == False:                               #validamos la respuesta del descuento, si no es una letra o esta vacia, se le pide que ingrese una respuesta válida
#         print("Error, ingrese una respuesta válida (s/n)")
#         descuento = (input("el producto tiene descuento? (s/n) "))
#     if descuento == "s" or descuento == "S":
#         precioProducto = float(precioProducto) * 0.9           #si el producto tiene descuento, se le aplica un 10% de descuento al precio del producto
#     total = float(precioProducto) + total                     #se va sumando el precio del producto al total con descuento
# print(f"El total sin descuento es: {totalSinDescuento}")
# print(f"El total con descuento es: {total}")                   #imprimimos los resultados en pantalla
# print(f"Ahorro: {totalSinDescuento - total}")
# print(f"Promedio por producto: {total / int(cantProductos):.2f}")


# #ejercicio2 "acceso al campus y menu seguro"
# contraseñaCorrecta = "Python123"                #definimos las credenciales correctas para el acceso al campus
# usuarioCorrecto = "usuario"
# intentos = 0
# print("Bienvenido al sistema de acceso al campus")
# usuario = input("Ingrese su usuario: ")          #se le pide al usuario que ingrese su usuario
# contraseña = input("Ingrese su contraseña: ")  #se le pide al usuario que ingrese su contraseña
# while usuario != usuarioCorrecto or contraseña != contraseñaCorrecta:            #si el usuario o la contraseña son incorrectos, se le pide que ingrese las credenciales nuevamente
#     print("Usuario o contraseña incorrectos, intente nuevamente")
#     usuario = input("Ingrese su usuario: ")
#     contraseña = input("Ingrese su contraseña: ")
#     intentos += 1
#     if intentos > 2:                #si el usuario ingresa las credenciales incorrectas 3 veces, se bloquea el acceso al campus
#         print("Demasiados intentos fallidos, acceso bloqueado")
#         exit()
# print("Acceso concedido, bienvenido al campus")     #si el usuario ingresa las credenciales correctas, se le da la bienvenida al campus
# while True:                    #se muestra el menú de opciones al usuario
#     print("Menu de opciones:")
#     print("1. Estado de inscripción")
#     print("2. Modificar contraseña")
#     print("3. Mensaje motivacional")
#     print("4. Salir")
#     opcion = input("Seleccione una opción: ")        #se le pide al usuario que seleccione una opción del menú
#     while opcion.isdigit() == False :                 #si el usuario selecciona una opción inválida, se le pide que seleccione una opción válida
#         print("Error, seleccione una opción válida (solo números)")
#         opcion = input("Seleccione una opción: ")    
#     if opcion == "1":           #si el usuario selecciona la opción 1,
#         print("Su estado de inscripción es: Inscripto")   #se muestra el estado de inscripción del usuario
#     elif opcion == "2":         #si el usuario selecciona la opción 2,
#         nuevaContraseña = (input("Ingrese su nueva contraseña: "))   #se le pide al usuario que ingrese una nueva contraseña
#         while len(nuevaContraseña) < 6:          #si la nueva contraseña es menor a 6 caracteres, se le pide que ingrese una contraseña válida
#             print("Error, la contraseña debe tener al menos 6 caracteres")
#             nuevaContraseña = (input("Ingrese su nueva contraseña: "))
#         contraseñaCorrecta = nuevaContraseña       #si la nueva contraseña es válida, se actualiza la contraseña correcta
#         print("Contraseña modificada exitosamente")
#     elif opcion == "3":         #si el usuario selecciona la opción 3,
#         print("¡Sigue adelante, estás haciendo un gran trabajo!")   #se muestra un mensaje motivacional al usuario
#     elif opcion == "4":         #si el usuario selecciona la opción 4,
#         print("Gracias por usar el sistema, hasta luego!")   #se muestra un mensaje de despedida al usuario y se sale del programa
#         break
#     else:                       #si el usuario selecciona una opción inválida, se le pide que seleccione una opción válida
#         print("Opción inválida, seleccione una opción válida")

#ejercicio3 "agenda de turnos con nombres"

# turnosLunes = 0                       #se definen las variables para contar los turnos agendados para cada día y para almacenar los nombres de los pacientes en cada turno
# turnosMartes = 0
# turno1 = "Libre"
# turno2 = "Libre"
# turno3 = "Libre"
# turno4 = "Libre"
# turno5 = "Libre"
# turno6 = "Libre"
# turno7 = "Libre"
 
# print("Bienvenido a la agenda de turnos")
# operador = input("Ingrese su nombre: ")          #se le pide al operador que ingrese su nombre
# while operador.isalpha() == False:               #si el nombre del operador no es solo letras o esta vacio, se le pide que ingrese un nombre válido
#     print("Error, ingrese un nombre válido (solo letras)")
#     operador = input("Ingrese su nombre: ")
# while True:                    #se muestra el menú de opciones al operador
#     print("menu de opciones:")
#     print("1. Agendar turno")
#     print("2. Cancelar turno")
#     print("3. Ver turnos agendados")
#     print("4. Ver resumen general")
#     print("5. Salir")
#     opcion = input("Seleccione una opción: ")        #se le pide al operador que seleccione una opción del menú
#     while opcion.isdigit() == False :                 #si el operador selecciona una opción inválida, se le pide que seleccione una opción válida
#         print("Error, seleccione una opción válida (solo números)")
#         opcion = input("Seleccione una opción: ")
#     if opcion == "1":           #si el operador selecciona la opción 1,
#         turno = input("Ingrese 1 para seleccionar lunes o 2 para seleccionar martes: ")   #se le pide al operador que seleccione un día para agendar el turno
#         while turno != "1" and turno != "2":         #si el operador selecciona un día inválido, se le pide que seleccione un día válido
#             print("Error, seleccione un día válido (1 para lunes o 2 para martes)")
#             turno = input("Ingrese 1 para seleccionar lunes o 2 para seleccionar martes: ")
#         if turno == "1" and turnosLunes == 4:       #si el operador selecciona lunes y ya hay 4 turnos agendados para ese día, se le informa que no hay más turnos disponibles para ese día
#             print("No hay más turnos disponibles para el lunes")
#             continue
#         elif turno == "2" and turnosMartes == 3:    #si el operador selecciona martes y ya hay 4 turnos agendados para ese día, se le informa que no hay más turnos disponibles para ese día
#             print("No hay más turnos disponibles para el martes")
#             continue
#         paciente = input("Ingrese el nombre del paciente: ")    #se le pide al operador que ingrese el nombre del paciente
#         paciente = paciente.capitalize()  #se convierte el nombre del paciente a mayúsculas
#         while paciente.isalpha() == False:                      #si el nombre del paciente no es solo letras o esta vacio, se le pide que ingrese un nombre válido
#             print("Error, ingrese un nombre válido (solo letras)")
#             paciente = input("Ingrese el nombre del paciente: ")
#         if turno == "1":                                     #cuando el operador selleciona un dia valido se muestra un mensaje de confirmación del turno agendado
#             print(f"Turno agendado para el lunes, {paciente}")
#             turnosLunes += 1
#             if turno1 == "Libre":          #se asigna el nombre del paciente al primer turno disponible para ese día
#                 turno1 = paciente
#             elif turno2 == "Libre":
#                 turno2 = paciente
#             elif turno3 == "Libre":
#                 turno3 = paciente
#             else:
#                 turno4 = paciente
#         elif turno == "2":     
#             print(f"Turno agendado para el martes, {paciente}")
#             turnosMartes += 1
#             if turno5 == "Libre":          #se asigna el nombre del paciente al primer turno disponible para ese día
#                 turno5 = paciente
#             elif turno6 == "Libre":
#                 turno6 = paciente
#             elif turno7 == "Libre":
#                 turno7 = paciente       
#     if opcion == "2":           #si el operador selecciona la opción 2,
#         turnoCancelado = input("ingrece el nombre del paciente para cancelar su turno: ")   #se le pide al operador que ingrese el nombre del paciente para cancelar su turno
#         while turnoCancelado.isalpha() == False:       #si el nombre del paciente no es solo letras o esta vacio, se le pide que ingrese un nombre válido
#             print("Error, ingrese un nombre válido (solo letras)")
#             turnoCancelado = input("ingrece el nombre del paciente para cancelar su turno: ")
#         turnoCancelado = turnoCancelado.capitalize()   #se convierte el nombre del paciente a mayúsculas para compararlo con los turnos agendados    
#         if turnoCancelado == turno1:      #si el nombre del paciente coincide con el primer turno del lunes, se cancela ese turno y se muestra un mensaje de confirmación
#             turno1 = "Libre"
#             turnosLunes -= 1
#             print(f"Turno cancelado para el lunes, {turnoCancelado}")
#         elif turnoCancelado == turno2:    #si el nombre del paciente coincide con el segundo turno del lunes, se cancela ese turno y se muestra un mensaje de confirmación
#             turno2 = "Libre"
#             turnosLunes -= 1
#             print(f"Turno cancelado para el lunes, {turnoCancelado}")
#         elif turnoCancelado == turno3:    #si el nombre del paciente coincide con el tercer turno del lunes, se cancela ese turno y se muestra un mensaje de confirmación
#             turno3 = "Libre"
#             turnosLunes -= 1
#             print(f"Turno cancelado para el lunes, {turnoCancelado}")
#         elif turnoCancelado == turno4:    #si el nombre del paciente coincide con el cuarto turno del lunes, se cancela ese turno y se muestra un mensaje de confirmación
#             turno4 = "Libre"
#             turnosLunes -= 1
#             print(f"Turno cancelado para el lunes, {turnoCancelado}")
#         elif turnoCancelado == turno5:    #si el nombre del paciente coincide con el primer turno del martes, se cancela ese turno y se muestra un mensaje de confirmación
#             turno5 = "Libre"
#             turnosMartes -= 1
#             print(f"Turno cancelado para el martes, {turnoCancelado}")
#         elif turnoCancelado == turno6:    #si el nombre del paciente coincide con el segundo turno del martes, se cancela ese turno y se muestra un mensaje de confirmación
#             turno6 = "Libre"
#             turnosMartes -= 1
#             print(f"Turno cancelado para el martes, {turnoCancelado}")
#         elif turnoCancelado == turno7:    #si el nombre del paciente coincide con el tercer turno del martes, se cancela ese turno y se muestra un mensaje de confirmación
#             turno7 = "Libre"
#             turnosMartes -= 1
#             print(f"Turno cancelado para el martes, {turnoCancelado}")
#         else:                           #si el nombre del paciente no coincide con ningún turno agendado, se muestra un mensaje de error
#             print("Error, no se encontró un turno agendado para ese paciente")
#     if opcion == "3":           #si el operador selecciona la opción 3,
#         print("Turnos agendados para el lunes:")     #se muestran los turnos agendados para el lunes
#         print(f"Turno 1: {turno1}")
#         print(f"Turno 2: {turno2}")
#         print(f"Turno 3: {turno3}")
#         print(f"Turno 4: {turno4}")
#         print("Turnos agendados para el martes:")    #se muestran los turnos agendados para el martes
#         print(f"Turno 1: {turno5}")
#         print(f"Turno 2: {turno6}")
#         print(f"Turno 3: {turno7}")
#     if opcion == "4":           #si el operador selecciona la opción 4,
#         print(f"Total de turnos agendados para el lunes: {turnosLunes} y tunos libres {4 - turnosLunes}")   #se muestra el total de turnos agendados para el lunes
#         print(f"Total de turnos agendados para el martes: {turnosMartes} y turnos libres {3 - turnosMartes}")#se muestra el total de turnos agendados para el martes 
#         if turnosLunes > turnosMartes:     #se compara el total de turnos agendados para el lunes y el martes, y se muestra un mensaje indicando cuál día tiene más turnos agendados
#             print("El lunes tiene más turnos agendados que el martes")
#         elif turnosMartes > turnosLunes:
#             print("El martes tiene más turnos agendados que el lunes")
#         else:
#             print("El lunes y el martes tienen la misma cantidad de turnos agendados")       
#     if opcion == "5":         #si el operador selecciona la opción 5,
#         print("Gracias por usar el sistema, hasta luego!")   
#         break


#ejercicio4 "scape room"

# energia = 100
# tiempo = 12
# cerraduras_abiertas = 0
# alarma = False
# codigo_parcial = ""
# contadorSpam = 0
# contadorHackeo = 0
# nombreAgente = input("Ingrese su nombre, agente: ")     #se le pide al jugador que ingrese su nombre
# while nombreAgente.isalpha() == False:               #si el nombre del jugador no es solo letras o esta vacio, se le pide que ingrese un nombre válido
#     print("Error, ingrese un nombre válido (solo letras)")
#     nombreAgente = input("Ingrese su nombre, agente: ")
# print(f"Bienvenido al scape room, agente {nombreAgente}")     #se le da la bienvenida al jugador
# print("Tu misión es abrir las 3 cerraduras para escapar de la habitación antes de que se acabe el tiempo o la energía, y sin activar la alarma")    #se explica la misión al jugador
# while cerraduras_abiertas < 3 and energia > 0 and tiempo > 0 : #mientras el jugador no haya abierto las 3 cerraduras, tenga energía y tiempo , se le muestran las opciones para abrir las cerraduras
#     if alarma == True:        #si el jugador ha activado la alarma, se le muestra un mensaje de advertencia 
#         print("CUIDADO ¡Alarma activada! CUIDADO")
#     print(f"Energía: {energia} | Tiempo: {tiempo} horas | Cerraduras abiertas: {cerraduras_abiertas}")   #se muestra el estado actual del jugador
#     print("Opciones para abrir las cerraduras:")
#     print("1. Forzar cerradura (-20 de energia y -2 de tiempo)")
#     print("2. Hackear panel (-10 de energia y -3 de tiempo)")
#     print("3. Descansar ( sin alarma:+15 de energia y -1 de tiempo,con alarma:+5 energia y -1 de tiempo)")
#     opcion = input("Seleccione una opción: ")        #se le pide al jugador que seleccione una opción para abrir las cerraduras
#     while opcion.isdigit() == False or opcion not in ["1", "2", "3"]:                 #si el jugador selecciona una opción inválida, se le pide que seleccione una opción válida
#         print("Error, seleccione una opción válida (1, 2 o 3)")
#         opcion = input("Seleccione una opción: ")
#     if opcion == "1":
#         contadorSpam += 1
#         if contadorSpam >= 3:     #si el jugador selecciona la opción 1 tres veces seguidas, se activa la alarma
#             alarma = True
#             energia -= 20
#             tiempo -= 2
#             print("La cerradura se trabo, ¡cuidado! La alarma se ha activado")
#         else:
#          energia -= 20
#          tiempo -= 2
#          cerraduras_abiertas += 1
#          print("Has forzado una cerradura, ¡bien hecho!")
#     elif opcion == "2": #si el jugador selecciona la opcion 2 se le pide que ingrese 4 digitos para intentar hackear el panel, si lo hace dos veces seguidas se abre una cerradura
#         contadorSpam = 0
#         contadorHackeo += 1
#         energia -= 10
#         tiempo -= 3
#         for i in range(0, 4):     
#             print("Ingrese el codigo!")
#             codigo_parcial += input(str())         #se va formando el código parcial para abrir las cerraduras
#         if contadorHackeo == 2:     #si el jugador selecciona la opción 2 dos veces seguidas
#             print("¡Hackeo exitoso! Una cerradura se ha abierto")
#             cerraduras_abiertas += 1
#             contadorHackeo = 0
#     elif opcion == "3": #si el jugador selecciona la opción 3, se le da la opción de descansar para recuperar energía, pero pierde tiempo, si la alarma esta activada, recupera menos energía
#         contadorSpam = 0
#         contadorHackeo = 0
#         if alarma == False:
#             energia += 15
#             tiempo -= 1
#             print("Has descansado y recuperado energía, ¡bien hecho!")
#         else:
#             energia += 5
#             tiempo -= 1
#             print("Has descansado pero la alarma sigue activada, has recuperado menos energía")
#     if alarma == True and tiempo <= 3 and cerraduras_abiertas < 3:        #si la alarma esta activa y el tiempo es 3 o menos mientras el jugador no ha abierto las 3 cerraduras,el juego termina 
#         print("Lo siento agente, el sistema se bloqueo por la alarma, no has podido escapar a tiempo")
#         break
# if cerraduras_abiertas == 3:     #si el jugador ha abierto las 3 cerraduras, se le muestra un mensaje de felicitaciones
#     print(f"¡Felicidades agente {nombreAgente}! Has abierto las 3 cerraduras y escapado de la habitación a tiempo")
# print(f"Gracias por jugar, {nombreAgente}!")
        
# ejercicio 5 "scaperoom:La arena del gladiador"     
# vidaGladiador = 100  
# vidaEnemigo = 100   
# pocionesVida = 3 
# dañoBase = 15  
# dañoBase_enemigo = 12   
# turnoGladiador = True   
# criticoGladiador = dañoBase * 1.5
# print("Bienvenido a la arena del gladiador")     #se le da la bienvenida al jugador
# nombreGladiador = input("Ingrese el nombre de su gladiador: ")     #se le pide al jugador que ingrese el nombre de su gladiador
# while nombreGladiador.isalpha() == False:               #si el nombre del gladiador no es solo letras o esta vacio, se le pide que ingrese un nombre válido
#     print("Error, ingrese un nombre válido (solo letras)")
#     nombreGladiador = input("Ingrese el nombre de su gladiador: ")
# print(f"¡Bienvenido a la arena, gladiador {nombreGladiador}!")     #se le da la bienvenida al gladiador
# print("Tu misión es derrotar al enemigo en la arena, utilizando tus habilidades y estrategias para sobrevivir y ganar la batalla")    #se explica la misión al jugador
# while vidaGladiador > 0 and vidaEnemigo > 0: #mientras el jugador o el enemigo tengan vida el juego continua
#     if turnoGladiador:     #si es el turno del gladiador, se le muestran las opciones de ataque y defensa
#       print(f"Vida del gladiador: {vidaGladiador} | Vida del enemigo: {vidaEnemigo} | Pociones de vida: {pocionesVida}")   #se muestra el estado actual del jugador
#       print("Qué acción deseas realizar?")
#       print("1. Ataque pesado")
#       print("2. Rafaga veloz")
#       print("3. Curar con poción de vida")
#       opcion = input("Seleccione una opción: ")        #se le pide al jugador que seleccione una opción para atacar o defenderse
#       while opcion.isdigit() == False or opcion not in ["1", "2", "3"]:                 #si el jugador selecciona una opción inválida, se le pide que seleccione una opción válida
#         print("Error, seleccione una opción válida (1, 2 o 3)")
#         opcion = input("Seleccione una opción: ")
#       if opcion == "1":   #si el jugador selecciona la opción 1
#          if vidaEnemigo < 20:  
#              vidaEnemigo -= criticoGladiador  #si la vida del enemigo es menor a 20 se realiza un golpe critico que hace un 50% más de daño
#              print(f"¡Golpe crítico! Has infligido {criticoGladiador} de daño al enemigo")
#              turnoGladiador = False    #se cambia el turno al enemigo
#          else:
#              vidaEnemigo -= dañoBase
#              print(f"Has infligido {dañoBase} de daño al enemigo")
#              turnoGladiador = False    #se cambia el turno al enemigo
#       elif opcion == "2": #si el jugador selecciona la opción 2 
#           for i in range(0, 3):     #se realiza una rafaga de 3 ataques que hacen 5 de daño cada uno
#               vidaEnemigo -= 5
#               print(f"Has infligido 5 de daño al enemigo")
#           turnoGladiador = False    #se cambia el turno al enemigo
#       elif opcion == "3": #si el jugador selecciona la opción 3
#           if pocionesVida > 0:   #si el jugador tiene pociones de vida disponibles, se cura 30 puntos de vida
#               vidaGladiador += 30
#               pocionesVida -= 1
#               print("Has utilizado una poción de vida y recuperado 30 puntos de vida")
#               turnoGladiador = False    #se cambia el turno al enemigo
#           else:
#               print("No tienes pociones de vida disponibles y pi3erdes tu turno")   #si el jugador no tiene pociones de vida disponibles, pierde su turno
#               turnoGladiador = False
#     else:      #Turno del enemigo, el enemigo ataca al jugador y le inflige daño
#         vidaGladiador -= dañoBase_enemigo   #el enemigo ataca al jugador y le inflige daño
#         print(f"El enemigo te ha atacado e infligido {dañoBase_enemigo} de daño")
#         turnoGladiador = True    #se cambia el turno al jugador
# if vidaGladiador <= 0:    #si la vida del jugador es menor o igual a 0, se muestra un mensaje de derrota
#     print(f"Lo siento, {nombreGladiador}, has sido derrotado en la arena. ¡Inténtalo de nuevo para vengar tu honor!")
# elif vidaGladiador > 0:   #si la vida del gladiador es mayor a 0, se muestra un mensaje de victoria
#     print(f"¡Felicidades, {nombreGladiador}! Has derrotado al enemigo en la arena y ganado la batalla. ¡Eres un verdadero campeón!")