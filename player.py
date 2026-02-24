import random
import time

# Clase Arma
class Arma:
    def __init__(self, nombre, ataque, tipo):
        self.nombre = nombre
        self.ataq = ataque
        self.tipo = tipo
        self.nivel = 1

    # Por ahora nada de mejoras
    def mejorar(self, precio):
        if precio == 50:
            self.ataq += 20 + (self.nivel * 3)
            print(f"{self.nombre} ha sido mejorada.\nDaño: {self.ataq}")
            time.sleep(0.5)
        else:
            print("\nIntroduce un precio correcto")
            time.sleep(0.5)

    # Muestra las estadísticas del arma
    def stats_arma(self):
        # print(f"Nombre: {self.nombre}\nTipo: {self.tipo}\nNivel: {self.nivel}\nDaño: {self.ataq}")
        print(f"Nombre: {self.nombre}\nTipo: {self.tipo}\nAtaque: {self.ataq}")
        time.sleep(0.5)


# Clase personaje
class Personaje:

    def __init__(self, nombre, arma):
        self.nombre = nombre
        self.arma = arma
        # El ataque se complementa con el ataque del arma
        self.ataque = 10 + self.arma.ataq
        self.defensa = 20
        self.vida = 200
        self.nivel = 1
        # Para subir de nivel
        self.victorias_necesarias = 10 + self.nivel
        self.evasion = 5
        self.aturdido = False
        self.victorias = 0
        self.oro = 0

    # Calcula el ataque
    def atacar(self, objetivo):
        print(f"\n{self.nombre} ataca.")
        # Hacemos la defensa y la almacenamos en una variable
        defensa_obj = objetivo.defender()
        ataq = (self.ataque + self.nivel) - defensa_obj
        # Si la evasión es -1 el ataque falla
        if defensa_obj == -1:
            ataq = 0
            print("\nEl ataque ha fallado!")
            time.sleep(0.5)
        # Si la defensa es superior al ataque, se ataca con 1 punto de daño
        # Esto pasará si el enemigo es muy fuerte, por lo que debemos subir niveles
        elif ataq < 1:
            print("\nHa bloqueado el ataque!")
            time.sleep(0.5)
            ataq = 1
        # Crítico
        elif random.randint(1,100) <= 10:
            ataq *= 2
            print("\n¡CRÍTICO!\n")
            time.sleep(0.5)
        # Si no se cumplen las condiciones especiales anteriores, se producirá un ataque normal
        else: 
            ataq = random.randint(round(ataq - (ataq / 2)), ataq)
            print(f"\n{ataq} puntos de daño!")
            time.sleep(0.5)

        objetivo.quitar_vida(ataq)
    
    # Calcula la defensa con la que se va a defender en un turno
    # Si la evasión se cumple, la defensa es -1 y el ataque contrario se reducirá a 0
    def defender(self):
        if random.randint(1, 100) < self.evasion:
            defen = -1
        else:
            defen = random.randint(round(self.defensa/2),self.defensa)
        return defen

    # Cuando te pegan
    def quitar_vida(self, cantidad):
        self.vida -= cantidad
        # Si el daño es superior a la vida pos vida a 0 y ya
        if self.vida < 0:
            self.vida = 0
        print(f"\n{self.nombre} recibe {cantidad} de daño. Vida actual: {self.vida}")
        time.sleep(1)

    # Saber si el personaje muere
    def muerte(self):
        return self.vida <= 0
    
    # Para subir de nivel y aumentar las stats
    def subir_nivel(self):
        self.nivel += 1
        self.vida += (10 + self.nivel)
        self.ataque += (8 + self.nivel)
        self.defensa += (5 + self.nivel)
        self.victorias_necesarias = 10 + self.nivel
        print(f"\n{self.nombre} ha subido al nivel {self.nivel}!")
        self.stats()
        time.sleep(0.5)
        oro_ganado = 100 + self.nivel
        self.oro += oro_ganado
        print(f"\n{self.nombre} ha ganado {oro_ganado} de oro.\nOro: {self.oro}")
        time.sleep(0.5)

    # Muestra las stats
    def stats(self):
        # print(f"\nNombre: {self.nombre}\nVida: {self.vida}\nNivel: {self.nivel}\nArma: {self.arma.nombre}")
        print(f"\nNombre: {self.nombre}\nVida: {self.vida}\nNivel: {self.nivel}\nArma: {self.arma.nombre}\nTipo: {self.arma.tipo}\nAtaque: {self.ataque}\nDefensa: {self.defensa}")
        time.sleep(0.5)

    # Estadísticas básicas encima de cada menú de opciones en cada turno
    # Para facilitar el acceso a información como pociones o magia
    def info(self, nombre_obj, obj):
        print(f"\n> Nombre: {self.nombre}           > Vida: {self.vida}           > Ataque: {self.arma.ataq}            > Defensa: {self.defensa}            > {nombre_obj}: {obj}")
        

# Clase Guerrero que hereda de Personaje
class Guerrero(Personaje):
    def __init__(self, nombre, arma):
        super().__init__(nombre, arma)
        self.evasion = 15
        self.ataque_guerrero = 30 + self.nivel + self.ataque
        self.cooldown = 3
        self.pociones = 2
        self.recarga = False

    def calcular_ataque_guerrero(self):
        return 30 + self.nivel + self.ataque

    def berserk_mode(self, enemigo):
        atack = self.calcular_ataque_guerrero() + random.randint(20,50)
        print(f"\n{self.nombre} usa el modo BERSERK!")
        time.sleep(1)
        print(f"\n{atack} puntos de daño!")
        time.sleep(0.5)
        enemigo.quitar_vida(atack)
        # Activamos la variable para el turno perdido de descarga
        self.recarga = True
        print(f"\n{self.nombre} se dañó a sí mismo.")
        time.sleep(0.5)
        vida_perdida = round(random.randint(10,30))
        self.quitar_vida(vida_perdida)

    # Ataque horizontal que funciona bajo un cooldown que bajará en cada turno
    # Con el cooldown a 0 se podrá usar el ataque
    def slash(self, enemigo):
        if self.cooldown <= 0:
            # El guerrero tiene el ataque del arma más el ataque del propio guerrero
            atack = self.calcular_ataque_guerrero()
            print(f"\n{self.nombre} usa slash!")
            time.sleep(1)
            print(f"\n{atack} puntos de daño!")
            time.sleep(0.5)
            enemigo.quitar_vida(atack)
            self.cooldown = 3
            time.sleep(0.5)
            return True
        else:
            print(f"\nEl ataque no está cargado. Turnos que quedan: {self.cooldown}.")
            time.sleep(0.5)
            return False
        
    # Pociones que recuperan vida
    # Cuando se acaben las pociones no se podrá usar esta habilidad
    def pocion(self):
        if self.pociones >= 1:
            self.pociones -= 1
            rec_vida = 50
            self.vida += rec_vida
            print(f"\n{self.nombre} recupera {rec_vida} puntos de vida.")
            print(f"Vida: {self.vida}")
            time.sleep(0.5)
            return True
        else:
            print(f"\n{self.nombre} no tiene más pociones.")
            time.sleep(0.5)
            return False


# Clase Mago que hereda de Personaje
class Mago(Personaje):
    def __init__(self, nombre, arma):
        super().__init__(nombre, arma)
        self.evasion = 5
        self.magia = 40
        self.carga_ragnarok = 0

    # Curación de vida que consume magia
    def curar(self):
        coste = 20
        if self.magia >= coste:
            self.magia -= coste
            rec_vida = 80
            self.vida += rec_vida
            print(f"\n{self.nombre} recupera {rec_vida} puntos de vida.")
            print(f"Vida: {self.vida}")
            time.sleep(0.5)
            return True
        else:
            print(f"\n{self.nombre} no tiene suficiente magia.")
            time.sleep(0.5)
            return False
    
    # Habilidad de ataque que consume magia
    def bola_de_fuego(self, enemy):
        coste = 40
        if self.magia >= coste:
            self.magia -= coste
            print(f"\n{self.nombre} usa Bola de Fuego!")
            time.sleep(1)
            print(f"\n{self.nombre} hace 80 puntos de daño!")
            time.sleep(0.5)
            enemy.quitar_vida(80)
            return True
        else:
            print(f"\n{self.nombre} no tiene suficiente magia.")
            time.sleep(0.5)
            return False

    # Habilidad de super ataque que consume magia
    # Este método tiene 3 fases
    # Fase 0 -> Esperando activación
    # Fase 1 -> Se ha activado pero está en recarga
    # Fase 2 -> Se activa el ataque y volvemos a fase 0
    def ragnarok(self, enemy):
        coste = 80

        # Fase 1
        if self.carga_ragnarok == 1:
            print("\nSe está cargando el hechizo...")
            time.sleep(0.5)
            self.carga_ragnarok = 2
            return True

        # Fase 2
        if self.carga_ragnarok == 2:
            print(f"\n{self.nombre} usa RAGNAROK!")
            time.sleep(1)
            ataque = 100 + random.randint(10,50)
            print(f"\n{self.nombre} hace {ataque} puntos de daño!")
            time.sleep(0.5)
            enemy.quitar_vida(ataque)
            self.carga_ragnarok = 0
            return True
        
        
        # Fase 0
        # Va detrás de las Fases 1 y 2 porque las dos primeras fases son comprobaciones pero esta es una decisión
        if self.magia >= coste:
            self.magia -= coste
            self.carga_ragnarok = 1
            print("\nComienza a reunir magia...")
            time.sleep(0.5)
            return True
        else:
            print(f"\n{self.nombre} no tiene suficiente magia.")
            time.sleep(0.5)
            return False


    # Recupera mágia
    def recuperacion(self):
        self.magia += 20
        print(f"\n{self.nombre} recupera magia.\nMagia actual: {self.magia}")
        time.sleep(0.5)

