#1)

nombre = ""
cantidad = 0
total_sin_descuento = 0
total_con_descuento = 0
total_descuentos = 0
precio = 0
descuento = ""

while True:
    nombre = input("Cliente: ").capitalize()
    if nombre.isalpha():
        print(f"Bienvenido {nombre}")
        break
    else:
        print("su nombre debe contener solo letras y no puede tener una cadena vacía")

while True:
    cantidad = input("Cantidad de productos: ")
    if cantidad.isdigit() and cantidad != "0":
        cantidad = int(cantidad)
        break
    else:
        print("la cantidad debe ser un numero entero positivo: ")

for i in range(cantidad):
    while True:
        precio = input(f"Producto {i + 1} - Precio: ")
        if precio.isdigit() and int(precio) != 0:
            precio = int(precio)
            break
        else:
            print("el precio debe ser entero y positivo")

    total_sin_descuento += precio

    while True:
        descuento :str = input("Descuento(S/N): ").strip().lower()
        if descuento == "s" or descuento == "n":
            break
        else:
            print("Escribió un caracter inválido")
    if descuento == "s":
        resto = precio * 10 / 100
        total_descuentos += resto

total_con_descuento = total_sin_descuento - total_descuentos

print(f"Total sin descuentos: ${total_sin_descuento}\nTotal con descuentos: ${total_con_descuento}\nAhorro: ${total_descuentos}\nPromedio por productos: ${total_con_descuento / cantidad}")

#2) 

print("____________________________")

usuario_correcto = "alumno"
clave_correcta = "python123"
acceso = False

for i in range(3):
    usuario = input(f"Intento {i + 1}/3 - Usuario: ")
    clave = input("Clave: ")
    if usuario == usuario_correcto and clave == clave_correcta:
        acceso = True
        print("Acceso concedido.")
        break
    else:
        print("Error: credenciales inválidas.")

if acceso == False:
    print("Cuenta bloqueada.")

if acceso == True:
    opcion = 0
    while True:
        print("1) Estado\n2) Cambiar clave\n3) Mensaje\n4) Salir")
        opcion = input("Opción: ")
        
        if opcion.isdigit():
            opcion = int(opcion)
            
            if opcion == 1:
                print("Inscripto")
            elif opcion == 2:
                while True:
                    nueva_clave = input("Nueva clave: ")
                    if len(nueva_clave) < 6:
                        print("mínimo 6 caracteres.")
                    else:
                        confirmacion = input("Confirme su clave: ")
                        if nueva_clave == confirmacion:
                            clave_correcta = nueva_clave
                            print("Clave cambiada con éxito.")
                            break
                        else:
                            print("La confirmacion y la clave no coinciden.")
            elif opcion == 3:
                print("Hazlo cansado\nHazlo sin ganas\nHazlo triste\nHazlo.")
            elif opcion == 4:
                break
            else:
                print("Error: opción fuera de rango.")
        else:
            print("Error: ingrese un número válido.")

#3)

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""
martes1 = ""
martes2 = ""
martes3 = ""

# 1. Pedir y validar nombre del operador
while True:
    nombre :str = input("Escriba su nombre como operador: ").capitalize()
    if nombre.isalpha():
        print(f"Bienvenido {nombre}")
        break
    else:
        print("Nombre inválido, su nombre debe contener solo letras.")

# 2. Menú principal
while True:
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")

    while True:
        opcion = input("Escriba una opción entre 1 - 5: ")
        if opcion.isdigit():
            opcion = int(opcion)
            if opcion < 6 and opcion != 0:
                break
            else:
                print("Su opcion debe estar entre 1 - 5")
        else:
            print("Caracter inválido")

    if opcion == 1:
        while True:
            diaTurno = input("Escriba su dia para asignarle turno: (Lunes o Martes): ").lower()
            if diaTurno == "lunes" or diaTurno == "martes":
                break
            else:
                print("Día inválido.")
        while True:
            nombrePaciente = input("Escriba su nombre: ").capitalize()
            if nombrePaciente.isalpha():
                break
            else:
                print("Nombre inválido, solo debe contener letras.")

        if diaTurno == "lunes":
            if nombrePaciente != lunes1 and nombrePaciente != lunes2 and nombrePaciente != lunes3 and nombrePaciente != lunes4:
                if lunes1 == "":
                    lunes1 = nombrePaciente
                elif lunes2 == "":
                    lunes2 = nombrePaciente
                elif lunes3 == "":
                    lunes3 = nombrePaciente
                elif lunes4 == "":
                    lunes4 = nombrePaciente
                else:
                    print("El día ya se encuentra completo.")
            else:
                print("Usted ya asignó un turno para este día.")
        elif diaTurno == "martes":
            if nombrePaciente != martes1 and nombrePaciente != martes2 and nombrePaciente != martes3:
                if martes1 == "":
                    martes1 = nombrePaciente
                elif martes2 == "":
                    martes2 = nombrePaciente
                elif martes3 == "":
                    martes3 = nombrePaciente
                else:
                    print("El día ya se encuentra completo.")
            else:
                print("Usted ya asignó un turno para este día.")

    elif opcion == 2:
        while True:
            diaTurno2 = input("Seleccione el día del turno a cancelar (lunes o martes): ").lower()
            if diaTurno2 == "lunes" or diaTurno2 == "martes":
                break
            else:
                print("Dia invalido.")
        while True:
            nombrePaciente2 = input("Escriba su nombre: ").capitalize()
            if nombrePaciente2.isalpha():
                break
            else:
                print("Nombre invalido.")

        if diaTurno2 == "lunes":
            if nombrePaciente2 == lunes1:
                lunes1 = ""
                print("Turno cancelado con exito.")
            elif nombrePaciente2 == lunes2:
                lunes2 = ""
                print("Turno cancelado con exito.")
            elif nombrePaciente2 == lunes3:
                lunes3 = ""
                print("Turno cancelado con exito.")
            elif nombrePaciente2 == lunes4:
                lunes4 = ""
                print("Turno cancelado con exito.")
            else:
                print("No se encontro un turno.")
        elif diaTurno2 == "martes":
            if nombrePaciente2 == martes1:
                martes1 = ""
                print("Turno cancelado con exito.")
            elif nombrePaciente2 == martes2:
                martes2 = ""
                print("Turno cancelado con exito.")
            elif nombrePaciente2 == martes3:
                martes3 = ""
                print("Turno cancelado con exito.")
            else:
                print("No se encontro un turno.")

    elif opcion == 3:
        while True:
            diaTurno3 = input("Seleccione el día del que quiere ver la agenda (lunes o martes): ").lower()
            if diaTurno3 == "lunes" or diaTurno3 == "martes":
                break
            else:
                print("Dia invalido.")
                
        if diaTurno3 == "lunes":
            print("Lunes\n")
            if lunes1 == "":
                print("Turno 1: (libre)")
            else:
                print(f"Turno 1: {lunes1}")
            if lunes2 == "":
                print("Turno 2: (libre)")
            else:
                print(f"Turno 2: {lunes2}")
            if lunes3 == "":
                print("Turno 3: (libre)")
            else:
                print(f"Turno 3: {lunes3}")
            if lunes4 == "":
                print("Turno 4: (libre)")
            else:
                print(f"Turno 4: {lunes4}")
        elif diaTurno3 == "martes":
            print("Martes\n")
            if martes1 == "":
                print("Turno 1: (libre)")
            else:
                print(f"Turno 1: {martes1}")
            if martes2 == "":
                print("Turno 2: (libre)")
            else:
                print(f"Turno 2: {martes2}")
            if martes3 == "":
                print("Turno 3: (libre)")
            else:
                print(f"Turno 3: {martes3}")

    elif opcion == 4:
        cont = 0
        cont2 = 0
        cont3 = 0
        cont4 = 0

        print("Lunes:")
        if lunes1 != "":
            cont += 1
        else:
            cont2 += 1
            
        if lunes2 != "":
            cont += 1
        else:
            cont2 += 1
            
        if lunes3 != "":
            cont += 1
        else:
            cont2 += 1
            
        if lunes4 != "":
            cont += 1
        else:
            cont2 += 1
            
        print(f"Ocupados: {cont}")
        print(f"Disponibles: {cont2}")

        print("Martes:")
        if martes1 != "":
            cont3 += 1
        else:
            cont4 += 1
            
        if martes2 != "":
            cont3 += 1
        else:
            cont4 += 1
            
        if martes3 != "":
            cont3 += 1
        else:
            cont4 += 1
            
        print(f"Ocupados: {cont3}")
        print(f"Disponibles: {cont4}")

        if cont > cont3:
            print("Dia con mas turnos: Lunes")
        elif cont < cont3:
            print("Dia con mas turnos: Martes")
        else:
            print("Empate entre ambos días.")

    elif opcion == 5:
        print("Cerrando programa...")
        break

#4)

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
bloqueado = False
contSpam = 0

while True:
    nombre = input("Nombre del agente: ")
    if nombre.isalpha():
        break
    else:
        print("Nombre invalido.")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and bloqueado == False:
    print("=== LA BÓVEDA === \n")
    print(f"Energía: {energia}")
    print(f"Tiempo: {tiempo}")
    print(f"Cerraduras abiertas: {cerraduras_abiertas}/3")
    
    if alarma == False:
        print("Alarma: OFF")
    else:
        print("Alarma: ON\n")
        
    print("1. Forzar cerradura")
    print("2. Hacker panel")
    print("3. Descansar\n")
    
    while True:
        opcion = input("Elija una accion(1,2 o 3): ")
        if opcion.isdigit() and (opcion < "4" and opcion != "0"):
            opcion = int(opcion)
            break
        else:
            print("Escribió un carácter inválido.")
            
    if opcion == 1:
        if contSpam < 2:
            energia -= 20
            tiempo -= 2
            contSpam += 1
            if energia < 20:
                while True:
                    opcionAlarma = input("\nRiesgo de activacion de alarma, escriba un número entre 1 y 3: ")
                    if opcionAlarma.isdigit():
                        opcionAlarma = int(opcionAlarma)
                        if opcionAlarma < 4 and opcionAlarma != 0:
                            break
                        else:
                            print("Numero invalido.")
                    else:
                        print("Caracter inválido.")
                        
                if opcionAlarma == 3:
                    alarma = True
                    print("Intento fallido, La alarma se ha encendido.")
                else:
                    print("Opción correcta, cerradura forzada con éxito")
                    cerraduras_abiertas += 1
            else:
                print("Cerradura forzada exitosamente.")
                cerraduras_abiertas += 1
        else:
            tiempo -= 2
            alarma = True
            print("La cerradura fue forzada demasiadas veces seguidas, La cerradura se trabó y se encendió la alarma.")
            
    elif opcion == 2:
        contSpam = 0
        energia -= 10
        tiempo -= 3
        print("\nHackeando...")
        for i in range(4):
            print(f"Paso {i + 1}/4")
            codigo_parcial += "K"
            if len(codigo_parcial) >= 8:
                cerraduras_abiertas += 1
                
    else:
        contSpam = 0
        tiempo -= 1
        if energia < 100:
            energia += 15
            if energia > 100:
                energia = 100
        else:
            print("La energía ya esta al máximo")
            
        if alarma == True:
            energia -= 10
            
    if alarma == True and tiempo <= 3 and cerraduras_abiertas < 3:
        bloqueado = True
        
if cerraduras_abiertas == 3:
    print("\n¡MISIÓN CUMPLIDA!\nLa bóveda fue abierta exitosamente.")
elif energia <= 0 or tiempo <= 0:
    print("\n¡MISIÓN FALLIDA!\nTe quedaste sin recursos.")
elif bloqueado == True:
    print("\n¡ALARMA ACTIVADA!\nLa bóveda entró en bloqueo permanente.")

#5)

vida_gladiador = 100
vida_enemigo = 100
pociones = 3
danio_pesado = 15
danio_enemigo = 12
turno_gladiador = True

print("\n--- BIENVENIDO A LA ARENA ---\n")
while True:
    nombreGladiador = input("Nombre del gladiador: ").capitalize()
    if nombreGladiador.isalpha():
        print(f"Bienvenido {nombreGladiador}")
        break
    else:
        print("Error: Solo se permiten letras.")

print("\n=== INICIO DEL COMBATE ===\n")
while vida_gladiador > 0 and vida_enemigo > 0:
    print("=== NUEVO TURNO ===\n")
    print(f"{nombreGladiador} (HP: {vida_gladiador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}\n")
    
    print("1. Ataque Pesado")
    print("2. Rafaga Veloz")
    print("3. Curar\n")
    
    while True:
        opcionATK = input("Seleccione una accion a realizar (1, 2 o 3): ")
        if opcionATK.isdigit():
            opcionATK = int(opcionATK)
            if opcionATK < 4 and opcionATK != 0:
                break
            else:
                print("Numero invalido")
        else:
            print("Caracter invalido, (solo numeros).")
            
    if opcionATK == 1:
        if vida_enemigo < 20:
            critico = danio_pesado * 1.5
            vida_enemigo -= critico
            print(f"\n¡Atacaste al enemigo por {critico} puntos de daño!")
        else:
            vida_enemigo -= danio_pesado
            print(f"\n¡Atacaste al enemigo por {danio_pesado} puntos de daño!")
            
    elif opcionATK == 2:
        print("\n>> ¡Inicias una ráfaga de golpes!\n")
        for i in range(3):
            vida_enemigo -= 5
            print("Golpe conectado por 5 de daño")
            
    elif opcionATK == 3:
        if pociones > 0:
            vida_gladiador += 30
            pociones -= 1
            print("\n¡Te has curado 30 puntos!")
        else:
            print("\n¡No quedan pociones!")
            
    if vida_enemigo > 0:
        vida_gladiador -= danio_enemigo
        print(f"\n¡El enemigo te atacó por {danio_enemigo} puntos de daño!\n")

if vida_gladiador > 0:
    print("¡VICTORIA!\n")
    print(f"{nombreGladiador} ha ganado la batalla.")
elif vida_gladiador <= 0:
    print("DERROTA.\n")
    print("Has caído en combate.")
    