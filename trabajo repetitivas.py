#actividad 1
#subiendo practica del
#trabajo practico
#(si es necesario que hayan cambios hagan un comit o creen una rama)

nombre = input("ingrese su nombre: ")
while nombre == "" or not nombre.isalpha() :
    print("error. ingrese solo letras")
    nombre = input("ingrese su nombre: ")
productos = input("cuantos productos va a comprar? ")
while not productos.isdigit() or productos == "0":
    print("error. ingrese caracteres validos")
    productos = input("cuantos productos va a comprar? ")

total_sin_descuento = 0
total_con_descuento = 0
productos = int(productos)
for i in range(productos):
    print(f"Producto {i+1}")

    precio = input("ingrese el precio: ")
    while not precio.isdigit() or precio == "0":
        print("error. ingrese un caracter valido")
        precio = input("ingrese el precio: ")

    precio = int(precio)

    descuento = input("tiene descuento? (S/N):")
    while descuento.lower() != "s" and descuento.lower() != "n":
        print("error. ingrese N o S.")
        descuento = input("tiene descuento? (S/N):")

    if descuento.lower() == "s":
        precio_descuento = precio - (precio * 0.10)
    else:
        precio_descuento = precio
    
    print(f"Producto {i+1} - Precio: {precio} Descuento (S/N): {descuento.lower()}")
    total_sin_descuento += precio
    total_con_descuento += precio_descuento
    #el resultado supero mis expectativas y estoy bien con el resultado,aunque siento que tengo que darle un par de toques mas en lo practico y menos en teorico,la teoria la tengo pero se me dificulta aplicarla de buena manera


ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / productos
print(f"Cliente: ",nombre)
print("cantidad de productos,",productos)
print("Total sin descuentos:", total_sin_descuento)
print("Total con descuentos:",total_con_descuento)
print("ahorro:", ahorro)
print(f"promedio por producto:{promedio:.2f}")



#actividad 2
usuario_correcto = "agustin"
clave_real = "agustin123"
usuario = input("ingrese su nombre de usuario: ")
intentos = 0
while usuario != usuario_correcto:
    intentos += 1
    usuario = input("usuario incorrecto, ingrese su usuario: ")
    if intentos == 3:
        print("has llegado al maximo de intentos,cuenta bloqueada")
        break

        usuario = input("error, intentelo nuevamente: ")
if usuario == usuario_correcto:
    clave = input("ingrese su clave: ")
    intentos_clave = 0
    while clave != clave_real:
        intentos_clave += 1
        if intentos_clave == 3: 
            print("has llegado al maximo de intentos,cuenta bloqueada")
        break
    clave = input("clave incorrect,ingrese su clave: ")
    if clave == clave_real:
      print("te has logeado correctamente")
      print(f"bienvenido {usuario_correcto}")

menu = True
while menu:
    print("1)ver estado de inscripcion")
    print("2)cambiar clave")
    print("3)mensaje motivacional.")
    print("4)salir.")
    seleccion = input("seleccione una opcion(1/2/3/4)")
    while not seleccion.isdigit() or int(seleccion) < 1 or int(seleccion) > 4:
        print("error, ingrese caracteres validos")
        seleccion = input("seleccione una opcion(1/2/3/4)")
    if seleccion == "1":
        print("estado de inscripcion: inscripto")
    elif seleccion == "2":
        nueva_clave = input("ingrese su nueva clave: ")
        while len(nueva_clave) < 6:
            print("error,minimo 6 caracteres la clave")
            nueva_clave = input("ingrese su nueva clave: ")
        clave_real = nueva_clave
        print("haz cambiado la clave correctamente.")
    elif seleccion == "3":
        print("Si entendés el error, ya estás más cerca que el que nunca lo intentó")
    elif seleccion == "4":
        print("saliendo...")
        menu = False
#en este punto es divertido corregir y buscar errores,pero fue realmente complicado para mi poder indentar correctamente el if y while,pero pude corregirlo

# actividad 3
nombre_real = input("ingrese su nombre")
menu = True

lunes1 = lunes2 = lunes3 = lunes4 = ""
martes1 = martes2 = martes3 = ""
#mostrar las opciones
while menu:

    print("1. Reservar")
    print("2. Cancelar")
    print("3. Ver agenda")
    print("4. Resumen")
    print("5. Salir")

    opcion = input("Ingrese una opcion: ")
#selector de lecciones
    if opcion == "1":
        dia = input("programe su dia (lunes/martes): ").lower()

        while dia != "lunes" and dia != "martes":
            print("error, dia invalido")
            dia = input("programe su dia (lunes/martes): ").lower()

        nombre = input("nombre a reservar: ")
        while not nombre.isalpha():
            print("error! ingrese caracteres validos:")
            nombre = input("nombre a reservar: ")

        if dia == "lunes":
            if lunes1 == "":
                lunes1 = nombre
            elif lunes2 == "":
                lunes2 = nombre
            elif lunes3 == "":
                lunes3 = nombre
            elif lunes4 == "":
                lunes4 = nombre
            else:
                print("no hay turno el lunes, intentando martes...")

                if martes1 == "":
                    martes1 = nombre
                    dia = "martes"
                elif martes2 == "":
                    martes2 = nombre
                    dia = "martes"
                elif martes3 == "":
                    martes3 = nombre
                    dia = "martes"
                else:
                    print("no hay turnos disponibles")
                    continue

        elif dia == "martes":
            if martes1 == "":
                martes1 = nombre
            elif martes2 == "":
                martes2 = nombre
            elif martes3 == "":
                martes3 = nombre
            else:
                print("no hay turnos disponibles")
                continue

        print("su dia de reserva es", dia, ", a nombre de", nombre)

    elif opcion == "2":
        dia_reserva = input("ingrese su dia de reservacion(lunes/martes): ").lower()

        while dia_reserva != "lunes" and dia_reserva != "martes":
            print("error,dia invalido")
            dia_reserva = input("ingrese su dia de reservacion(lunes/martes): ").lower()
        nombre_reserva = input("ingrese su nombre reservado: ")
        while not nombre_reserva.isalpha():
            print("error, ingrese un caracter valido")
            nombre_reserva = input("ingrese su nombre reservado: ")
        if dia_reserva == "lunes":
            if nombre_reserva == lunes1:
                lunes1 = ""
                print("reserva cancelada")
            elif nombre_reserva == lunes2:
                lunes2 = ""
                print("reserva cancelada")
            elif nombre_reserva == lunes3:
                lunes3 = ""
                print("reserva cancelada")
            elif nombre_reserva == lunes4:
                lunes4 = ""
                print("reserva cancelada")
            else:
                print("no se encontro la reserva en lunes")

        elif dia_reserva == "martes":
            if nombre_reserva == martes1:
                martes1 = ""
                print("reserva cancelada")
            elif nombre_reserva == martes2:
                martes2 = ""
                print("reserva cancelada")
            elif nombre_reserva == martes3:
                martes3 = ""
                print("reserva cancelada")
            else:
                print("no se encontro la reserva en martes")

    elif opcion == "3":
        dia = input("ingrese el dia (lunes/martes): ").lower()

        while dia != "lunes" and dia != "martes":
            print("error, dia invalido")
            dia = input("ingrese el dia (lunes/martes): ").lower()

        print("Agenda del", dia)

        if dia == "lunes":
            print("Turno 1:", lunes1 if lunes1 != "" else "(libre)")
            print("Turno 2:", lunes2 if lunes2 != "" else "(libre)")
            print("Turno 3:", lunes3 if lunes3 != "" else "(libre)")
            print("Turno 4:", lunes4 if lunes4 != "" else "(libre)")

        elif dia == "martes":
            print("Turno 1:", martes1 if martes1 != "" else "(libre)")
            print("Turno 2:", martes2 if martes2 != "" else "(libre)")
            print("Turno 3:", martes3 if martes3 != "" else "(libre)")

    elif opcion == "4":

        ocupados_lunes = 0
        if lunes1 != "":
            ocupados_lunes += 1
        if lunes2 != "":
            ocupados_lunes += 1
        if lunes3 != "":
            ocupados_lunes += 1
        if lunes4 != "":
            ocupados_lunes += 1

        ocupados_martes = 0
        if martes1 != "":
            ocupados_martes += 1
        if martes2 != "":
            ocupados_martes += 1
        if martes3 != "":
            ocupados_martes += 1

        disponibles_lunes = 4 - ocupados_lunes
        disponibles_martes = 3 - ocupados_martes

        print("----- RESUMEN -----")
        print("Lunes - ocupados:", ocupados_lunes, " disponibles:", disponibles_lunes)
        print("Martes - ocupados:", ocupados_martes, "disponibles:", disponibles_martes)

        if ocupados_lunes > ocupados_martes:
            print("El dia con mas turnos es: lunes")
        elif ocupados_martes > ocupados_lunes:
            print("El dia con mas turnos es: martes")
        else:
            print("Hay empate entre lunes y martes")
    elif opcion == "5":
        print("cerrando...")
        menu = False

    else:
        print("opcion invalida")
#la mayor dificultad que tuve con este trabajo fueron las identaciones ,ya que el minimo error provocaba error o se hacia un bucle infinito

           



#actividad 4

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar = 0
nombre_agente = input("ingrese el nombre del agente: ")
while not nombre_agente.isalpha(): 
    print("error,ingrese solo letras")
    nombre_agente = input("ingrese el nombre del agente: ")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    print("estado --> energia:", energia, "tiempo:", tiempo, "cerraduras", cerraduras_abiertas,"alarma", alarma)
    print("1.forzar cerradura")
    print("2.hackear panel")
    print("3.descansar")
    opciones = input("ingrese el numero de accion: ")
    while not opciones.isdigit() or opciones < "1" or opciones > "3":
        print("error! ingrese un valor correcto")
        opciones = input("ingrese el numero de accion: ")
    if opciones == "1":
        forzar +=1
        energia -=20
        tiempo-=2
        if forzar == 3 :
            print("haz forzado 3 veces seguidas ,la cerradura se trabo")
            alarma = True
        else:
            if energia < 40:
                print("ten cuidado, riesgo de alarma!")
                num = input("ingrese un numero del 1-3: ")
                while not num.isdigit() or num < "1" or num > "3":
                    print("error,ingrese un valor permitido: ")
                    num = input("ingrese un numero del 1-3: ")
                if num == "3":
                    print("has activado la alarma")
                    alarma = True
                elif num == "1" or num == "2":
                    if not alarma:
                        cerraduras_abiertas +=1
                        print("felicidades! haz abierto la cerradura",cerraduras_abiertas)
                else:
                    if not alarma:
                        cerraduras_abiertas +=1
                        print("abriste una cerradura:", cerraduras_abiertas)
    elif opciones == "2":
        forzar = 0
        energia -=10
        tiempo -=3
        for i in range(4):
            print("hackeando...")
            codigo_parcial +="A"
        
        print("codigo actual",codigo_parcial)

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas +=1
            print("hackeo completo! abriste una cerradura", cerraduras_abiertas)
        
    elif opciones == "3":
        print("dezcansndo...")
        energia +=15
        if energia > 100:
            energia = 100
        tiempo -=1
        if alarma:
            energia -= 10
            print("alarma activada,energia extra consumida!")
        
    if alarma and tiempo <= 3:
        print("sistema bloqueado,haz perdido")
        break
    if cerraduras_abiertas == 3:
        print("victoria!")
        break
    if energia <= 0 or tiempo <= 0:
        print("derrota!")
        break
    # a este punto pude resolver bien mis dudas gracias al material teorico y a videos,pero solo me llevo tiempo
    


        
#arena del gladiador
nombre = input("ingrese su nombre de personaje: ")
while not nombre.isalpha():
    print("Error:solo se permiten letras")
    nombre = input("ingrese su nombre de personaje: ")

Vida_del_gladiador = 100
vida_del_enemigo = 100
pociones_vida = 100
daño_base_ataquePesado = 15
daño_base_enemigo = 12
turno_gladiador = True

while Vida_del_gladiador > 0 and vida_del_enemigo > 0:
    print(f"vida:{Vida_del_gladiador} ---- vida del enemigo: {vida_del_enemigo}")
    print(f"pociones restantes:{pociones_vida}")
    print("1.ataque pesado")
    print("2.rafaga veloz")
    print("3.curar")
    opcion = input("eliga del 1-3: ")
    while not opcion.isdigit() or opcion < "1" or opcion > "3":
        print("error ingrese un valor valido")
        opcion = input("eliga del 1-3: ")
     
    if opcion == "1":
        daño = daño_base_ataquePesado

        if vida_del_enemigo < 20:
            daño *= 1.5
            print("¡Daño crítico!")

        vida_del_enemigo -= daño
        print("Atacaste por", daño)
        
    elif opcion == "2":
        for i in range(3):
            vida_del_enemigo -=5
            print("Golpe conectado por 5 de daño!")
      
    elif opcion == "3":
        if pociones_vida > 0:
            Vida_del_gladiador +=30
            pociones_vida -=1
            print("te curaste 30 de vida")
            if Vida_del_gladiador > 100:
                Vida_del_gladiador = 100
        elif pociones_vida == 0:
            print("No quedan mas Pociones!")
            print("haz perdido el turno")
        
    if vida_del_enemigo > 0:
       Vida_del_gladiador -= daño_base_enemigo
       print("El enemigo te ataco por",daño_base_enemigo,"puntos de daño")

if Vida_del_gladiador > 0:
    print("¡VICTORIA! Derrotaste al enemigo")
else:
    print("¡DERROTA! Has caído en combate")
 
