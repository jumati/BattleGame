from player import Arma, Guerrero, Mago
from enemy import Enemigo
import random
import time
import json
import os
import sys
# Acceso 
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SAVE_PATH = os.path.join(BASE_DIR, "savegame.json")

# Mirar
def menu_inicio():
    while True:
        print("\n\n    Battle Game!\n")
        print("1. Nueva partida")
        print("2. Cargar partida")
        print("3. Salir")

        try:
            opcion = int(input("> > > "))
            assert opcion in [1, 2, 3]

            # NUEVA PARTIDA
            if opcion == 1:
                while True:
                    # Si existe una partida guardada, pedimos confirmación para borrarla y comenzar de nuevo
                    if os.path.exists(SAVE_PATH):
                        print("\nYa existe una partida guardada.")
                        print("¿Seguro que quieres sobrescribirla?:")
                        print("1. Sí\n2. No")
                        confirmar = int(input("> > > "))
                        assert confirmar in [1, 2]
                        # Si quiere sobrescribirla accedemos a guardar partida con el nuevo personaje que se va a crear y se guarda el personaje
                        # Luego accedemos a menu_partida 
                        if confirmar == 1:
                            personaje = crear_personaje()
                            guardar_partida(personaje)
                            menu_partida(personaje)
                            break
                        elif confirmar == 2:
                            # No se crea el personaje y volvemos al mismo menú
                            break
                        else:
                            print("No se ha podido iniciar una partida.")
                            time.sleep(0.5)
                            break
                    else:
                        personaje = crear_personaje()
                        guardar_partida(personaje)
                        menu_partida(personaje)
                        break
            # CARGAR PARTIDA
            elif opcion == 2:
                personaje = cargar_partida()
                if personaje:
                    menu_partida(personaje)
                
            # Cierra el juego con una despedida a lo Super Mario
            elif opcion == 3:
                print("\n\n\nBye!")
                time.sleep(1)
                # Salimos del programa
                sys.exit()

        except (ValueError, AssertionError):
            print("Introduce valores válidos.")
            time.sleep(0.5)



# Menú partida
# Decide si queremos combatir, ir a la tienda o cerrar el juegos
def menu_partida(personaje):
    while True:
        print("\n   MENÚ\n")
        print("1. Combate")
        print("2. Tienda")
        print("3. Salir")
        try:
            opcion_menu = int(input("> > > "))
            assert opcion_menu in [1, 2, 3]

            # Se llama a combate por turnos
            # El personaje ya está creado por lo que lo añadimos como parámetro
            # Llamamos a la función crear enemigo para que cada combate sea un nuevo enemigo
            if opcion_menu == 1:
                combate_turnos(personaje, crear_enemigo())
                # Autoguardado
                guardar_partida(personaje)
                time.sleep(0.5)
            # Muestra la tienda
            # Se añadirá en el futuro
            elif opcion_menu == 2:
                print("\nLa tienda estará disponible próximamente...")
                time.sleep(1)
                
            # Cierra el juego con una despedida a lo Super Mario
            elif opcion_menu == 3:
                print("\nSaliendo de la partida.")
                print("\nGuardando partida...")
                guardar_partida(personaje)
                time.sleep(3)
                return
        except (ValueError, AssertionError):
            print("Introduce valores válidos.")
            time.sleep(0.5)



# Creación del personaje y su arma
def crear_personaje():
    while True:
        try:
            # Armas
            espada = Arma("Dragonslayer", 50, "Espada")
            baston = Arma("Bastón de madera", 10, "Bastón")
            # Personaje
            print("\nElige a tu personaje:")
            print("1. Guerrero")
            print("2. Mago")
            option = int(input("> > > "))
            assert option in [1, 2]
            # Creamos al personaje según la elección
            if option == 1:
                personaje = Guerrero("Guts", espada)
            elif option == 2:
                personaje = Mago("Gandalf", baston)

            print("\nHas elegido a tu personaje:")
            # Se muestran las stats
            personaje.stats()
            """
            if isinstance(personaje, Guerrero):
                espada.stats_arma()
            elif isinstance(personaje, Mago):
                baston.stats_arma()
            """
            break
        except (ValueError, AssertionError):
            print("Introduce valores válidos.")
            time.sleep(0.5)
        
    return personaje

# Enemigo
def crear_enemigo():
    enemigo = Enemigo()
    print("\nHa aparecido un enemigo:")
    enemigo.stats()
    """
    enemigo.arma.stats_arma()
    """
    return enemigo



# Muertes
# Están en dos funciones separadas porque hay momentos en los que conviene comprobarlo por separado

# Comprueba la muerte del jugador
def muerte_jugador(personaje):
    print(f"\n¡{personaje.nombre} ha sido derrotado!")
    time.sleep(1)
    print("\n\n¡HAS PERDIDO!")
    time.sleep(1)
    return "derrota"

# Comprueba la muerte del enemigo
def muerte_enemigo(enemigo, personaje):
    print(f"\n\n¡Has derrotado a {enemigo.nombre}!")
    time.sleep(1)
    # Comprueba si hemos muerto también con alguna habilidad o técnica enemiga en nuestro mismo turno
    if personaje.muerte():
        print(f"\n\n{personaje.nombre} también ha muerto debido a las heridas.")
        time.sleep(1)
        print("\n\n¡HAS PERDIDO!")
        time.sleep(1)
        return "derrota"
    return "victoria"

    

# Función para huir
def huir(enemigo):
    if random.randint(1, 100) <= enemigo.huir:
        print("\nHas conseguido escapar.")
        return True
    else:
        print("\nNo has podido escapar...")
        return False


def combate_turnos(personaje, enemigo):
    # Copia de las stats para recuperarlas al final del combate
    vida = personaje.vida
    ataque = personaje.ataque
    defensa = personaje.defensa
    evasion = personaje.evasion
    # Si es guerrero
    if isinstance(personaje, Guerrero):
        pass
    # Si es mago
    if isinstance(personaje, Mago):
        magia = personaje.magia

    # Resultado del combate (True, False, Huida)
    resultado = None

    # COMBATE
    turno = 1
    while not personaje.muerte() and enemigo.vida > 0:
        print(f"\n\n      TURNO {turno}")
        print("\nTU TURNO:")
        while True:
            try:
                # Muestra información en pantalla encima del menú
                # Se adapta para mostrar pociones en el caso del guerrero o la magia en el caso del mago
                if isinstance(personaje, Guerrero):
                    personaje.info("Pociones", personaje.pociones)
                if isinstance(personaje, Mago):
                    personaje.info("Magia", personaje.magia)

                # Si es guerrero y está en recarga, nos saltamos el turno
                if isinstance(personaje, Guerrero) and personaje.recarga:
                    personaje.recarga = False
                    print(f"\n{personaje.nombre} necesita descansar.")
                    break

                # Si es mago y está en recarga, nos saltamos el turno
                if isinstance(personaje, Mago) and personaje.carga_ragnarok in (1, 2):
                    personaje.ragnarok(enemigo)
                    break

                # Personaje aturdido
                if personaje.aturdido:
                    print(f"\n{personaje.nombre} está aturdido. No puede atacar")
                    personaje.aturdido = False
                    break
                
                # Menú
                print("\n¿Qué quieres hacer?")
                print("1. Ataque normal")
                # Dividimos el camino en si ha elegido un Guerrero o un Mago
                # Guerrero
                if isinstance(personaje, Guerrero):
                    # Muestra un mensaje u otro dependiendo de si la habilidad está lista o quedan turnos para que se active
                    if personaje.cooldown > 0:
                        print("2. Slash! (habilidad no lista)")
                    else:
                        print("2. Slash! (habilidad)")
                    print("3. Berserk (causa daño en el usuario. Requiere descansar un turno después del ataque)")
                    if personaje.pocion > 0:
                        print("4. Poción (+20 vida)")
                    print("0. Huir") 
                    # Elección
                    opcion_turno = int(input("> > > "))
                    assert opcion_turno in [1, 2, 3, 4, 0]
                    # Decisión según la elección tomada
                    if opcion_turno == 1:
                        personaje.atacar(enemigo)
                        break
                    # Si elige la opción 2 (slash) pero la habilidad está en cooldown, no entra en if mostrando mensaje y repitiendo bucle
                    elif opcion_turno == 2 and personaje.slash(enemigo):
                        break
                    # Si elige la opción 3 (berserk) pero luego obliga a descansar un turno, no entra en if mostrando mensaje y repitiendo bucle
                    elif opcion_turno == 3:
                        personaje.berserk_mode(enemigo)
                        break
                    # Si elige la opción 4 (poción) Pero no le quedan pociones, no permite usarla y repite el bucle
                    elif opcion_turno == 4 and personaje.pocion():
                        break
                    # Opción huir
                    elif opcion_turno == 0:
                        if huir(enemigo):
                            resultado = "huida"
                            break
                        else:
                            break
                # Mago
                elif isinstance(personaje, Mago):
                    # Terminamos de mostrar el menú del mago
                    print("2. Curar (+40 vida, -20 magia)")
                    print("3. Bola de fuego (-40 magia)")
                    print("4. Ragnarok (-80 magia. Requiere 2 turnos de carga)")
                    print("5. Recuperar (+20 magia)")
                    print("0. Huir") 
                    # Elección
                    opcion_turno = int(input("> > > "))
                    assert opcion_turno in [1, 2, 3, 4, 5, 0]
                    # Decisión según la elección tomada
                    if opcion_turno == 1:
                        personaje.atacar(enemigo)
                        break
                    # Si no tiene suficiente magia no entra y repite el bucle
                    elif opcion_turno == 2 and personaje.curar():
                        break
                    # Si no tiene suficiente magia no entra y repite el bucle
                    elif opcion_turno == 3 and personaje.bola_de_fuego(enemigo):
                        break
                    # Si no tiene suficiente magia no entra y repite el bucle
                    elif opcion_turno == 4 and personaje.ragnarok(enemigo):
                        break
                    elif opcion_turno == 5:
                        personaje.recuperacion()
                        break
                    # Opción huir
                    elif opcion_turno == 0:
                        if huir(enemigo):
                            resultado = "huida"
                            break
                        else:
                            break
                
                
                # No se sale del bucle hasta que decida una opción válida
            except (ValueError, AssertionError):
                print("Introduce valores válidos.")
                time.sleep(0.5)
               
        if resultado == "huida":
            break
        # Reducir cooldown en 1 turno
        if isinstance(personaje, Guerrero) and personaje.cooldown > 0:
            personaje.cooldown -= 1

        # Comprobar si enemigo murió
        if enemigo.muerte():
            resultado = muerte_enemigo(enemigo, personaje)
            break



        # Turno del enemigo
        
        print("\n\nTURNO DEL ENEMIGO:")
            
        # Comprobar si jugador murió
        if personaje.muerte():
            resultado = muerte_jugador(personaje)
            break

        #Hay un 10% de probabilidades de que el enemigo active una habilidad pasiva
        if random.randint(1, 10) == 1:
            enemigo.habilidades_enemigos(personaje)

        # Comprobar si enemigo murió por una habilidad
        if enemigo.muerte():
            resultado = muerte_enemigo(enemigo, personaje)
            break
        
        # Comprobar si jugador murió
        if personaje.muerte():
            resultado = muerte_jugador(personaje)
            break

        enemigo.atacar(personaje)

        # Comprobar si jugador murió
        if personaje.muerte():
            resultado = muerte_jugador(personaje)
            break

        # Mostrar estado actual
        personaje.stats()
        enemigo.stats()

        turno += 1
        time.sleep(1)


    # RESULTADO DEL COMBATE
    # VICTORIA
    if resultado == "victoria":
        # Sumamos victoria y restamos a las faltantes para nivel
        personaje.victorias += 1
        personaje.victorias_necesarias -= 1

        # Dinero obtenido
        recompensa = enemigo.recompensa()
        personaje.oro += recompensa
        print(f"\nOro obtenido: {recompensa}")
        time.sleep(0.5)
        print(f"\nOro: {personaje.oro}")
        time.sleep(0.5)
    # DERROTA
    elif resultado == "derrota":
        # Dinero perdido
        perdida = random.randint(10, 25)
        # Se lo restamos al oro que ya tenemos
        personaje.oro -= perdida
        # Si el oro es menor o igual que 0 igualamos oro a 0
        if personaje.oro < 0:
            personaje.oro = 0
        print(f"\nOro perdido: {perdida}")
        time.sleep(0.5)
        print(f"\nOro: {personaje.oro}")
        time.sleep(0.5)
    # HUIDA
    elif resultado == "huida":
        print("\nEscapas del combate.")
        time.sleep(0.5)

    # Devolvemos las estadísticas a su lugar
    personaje.vida = vida
    personaje.ataque = ataque
    personaje.defensa = defensa
    personaje.evasion = evasion
    # Si es guerrero
    if isinstance(personaje, Guerrero):
        personaje.cooldown = 3
        personaje.recarga = False
    # Si es mago
    if isinstance(personaje, Mago):
        personaje.magia = magia
        
    # Comprobación subida de nivel. Si quedan 0 o menos se sube de nivel
    if resultado == "victoria" and personaje.victorias_necesarias <= 0:
        # Subida de nivel
        personaje.subir_nivel()


    # GUARDAR
def guardar_partida(personaje):
    print("\nGuardando partida...")
    datos = {
        # Se necesita guardar el nombre de la clase en string. __class__ es la clase que es el objeto y __name__ es el nombre de dicha clase pero en str
        # Esto es necesario para saber qué tipo de objeto se debe crear cuando se carge el objeto desde el método cargar_partida()
        "clase": personaje.__class__.__name__,
        "nombre": personaje.nombre,
        "oro": personaje.oro,
        "victorias_necesarias": personaje.victorias_necesarias,
        "vida": personaje.vida,
        "nivel": personaje.nivel,
        "defensa": personaje.defensa,
        "evasion": personaje.evasion,
        "victorias": personaje.victorias,
        "arma": {
            "nombre": personaje.arma.nombre,
            "ataq": personaje.arma.ataq,
            "tipo": personaje.arma.tipo
        }
    }

    # Datos de cada clase
    # GUERRERO
    if isinstance(personaje, Guerrero):
        datos["pociones"] = personaje.pociones
        datos["cooldown"] = personaje.cooldown
    # MAGO
    if isinstance(personaje, Mago):
        datos["magia"] = personaje.magia
        datos["carga_ragnarok"] = personaje.carga_ragnarok

    # guarda el archivo como savegame.json
    with open(SAVE_PATH, "w") as f:
        json.dump(datos, f, indent=4)
    
    time.sleep(0.5)


# CARGAR PARTIDA
def cargar_partida():
    # Comprobamos que exista la partida
    # Si no existe lanzamos un mensaje
    if not os.path.exists(SAVE_PATH):
        print("\nNo hay partida guardada.")
        time.sleep(0.5)
        return None

    with open(SAVE_PATH, "r") as f:
        # Almacenamos el json en datos
        datos = json.load(f)

    # Pasamos los datos del arma a arma
    arma = Arma(
        datos["arma"]["nombre"],
        datos["arma"]["ataq"],
        datos["arma"]["tipo"]
    )

    # Cargamos los datos del tipo de personaje que tengamos
    # GUERRERO
    if datos["clase"] == "Guerrero":
        personaje = Guerrero(datos["nombre"], arma)
        personaje.pociones = datos["pociones"]
        personaje.cooldown = datos["cooldown"]
    # MAGO
    elif datos["clase"] == "Mago":
        personaje = Mago(datos["nombre"], arma)
        personaje.magia = datos["magia"]
        personaje.carga_ragnarok = datos["carga_ragnarok"]

    personaje.oro = datos["oro"]
    personaje.victorias_necesarias = datos["victorias_necesarias"]
    personaje.vida = datos["vida"]
    personaje.nivel = datos["nivel"]
    personaje.defensa = datos["defensa"]
    personaje.evasion = datos["evasion"]
    personaje.victorias = datos["victorias"]

    # Avisamos que todo está y ya
    print("\nPartida cargada correctamente.")
    time.sleep(0.5)
    personaje.stats()
    time.sleep(0.5)

    return personaje













