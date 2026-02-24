import random
import time

# Lista de nombres de armas
# Se asignará uno aleatorio
armas_enemigos = [
    "Espada oxidada",
    "Hacha de guerra",
    "Lanza afilada",
    "Maza de hierro",
    "Arco rústico",
    "Daga curva",
    "Martillo pesado",
    "Bastón mágico",
    "Alabarda",
    "Espada larga"
]

# Clase ArmaEnemigo
class ArmaEnemigo:
    def __init__(self):
        self.nombre = random.choice(armas_enemigos)
        self.ataq = random.randint(10, 40)

    # Stats del arma
    def stats_arma(self):
        print(f"\nNombre: {self.nombre}")
        time.sleep(1)

# Lista de nombres para los enemigos
# Se asignará uno aleatorio
nombres_enemigos = [
    "Orco",
    "Esqueleto",
    "No-muerto",
    "Goblin",
    "Troll",
    "Bandido",
    "Lobo salvaje",
    "Bruja",
    "Zombie",
    "Soldado corrupto"
    ]

# Clase enemigo
class Enemigo:
    def __init__(self):
        self.nombre = random.choice(nombres_enemigos)
        self.arma = ArmaEnemigo()
        self.vida = 180
        self.defensa = 15
        # El ataque se complementa con el ataque del arma
        self.ataque = random.randint(10, 20) + self.arma.ataq
        self.evasion = 5

        # Calculamos la probabilidad de huir con la Campana de Gaus
        # Mayor probabilidad de caer entre 35% y 65%
        # Menor probabilidad a más cerca del 10% y 90%
        # Centro en 50% con variabilidad de 15% (entre 35% y 65%)
        prob = random.gauss(50, 15)
        # Se limita entre 10% y 90% siendo los menos probables de salir
        prob = max(10, min(90, prob))
        # Añadimos la probabilidad a la variable de la clase
        self.huir = int(prob)

    # Calcula el ataque
    def atacar(self, objetivo):
        print(f"\n{self.nombre} ataca.")
        defensa_obj = objetivo.defender()
        ataq = self.ataque - defensa_obj
        # Si la evasión es -1 el ataque falla
        if defensa_obj == -1:
            ataq = 0
            print("\nEl ataque ha fallado!")
            time.sleep(1)
        # Si la defensa es superior al ataque, se ataca con 1 punto de daño
        # Esto pasará si el enemigo es muy fuerte, por lo que debemos subir niveles
        elif ataq < 1:
            print("\nHa bloqueado el ataque!")
            time.sleep(1)
            ataq = 1
        # Crítico
        elif random.randint(1,100) <= 10:
            ataq *= 2
            print("\n¡CRÍTICO!\n")
            time.sleep(1)
        # Si no se cumplen las condiciones especiales anteriores, se producirá un ataque normal
        else: 
            ataq = random.randint(round(ataq - (ataq / 2)), ataq)
            print(f"\n{ataq} puntos de daño!")
            time.sleep(1)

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
        # Si el daño es superior a la vida pues vida a 0 y se muere
        if self.vida < 0:
            self.vida = 0
        print(f"\n{self.nombre} recibe {cantidad} de daño. Vida actual: {self.vida}")
        time.sleep(2)

    # Saber si se muere
    def muerte(self):
        return self.vida <= 0

    # Stats del personaje
    def stats(self):
        # print(f"\nNombre: {self.nombre}\nVida: {self.vida}\nNivel: {self.nivel}\nArma: {arma_nombre}")
        print(f"\nNombre: {self.nombre}\nVida: {self.vida}\nArma: {self.arma.nombre}\nAtaque: {self.ataque}\nDefensa: {self.defensa}")
        time.sleep(1)

    def recompensa(self):
        return random.randint(10, 30)


    # Métodos personalizados
    def habilidades_enemigos(self, objetivo):
        # Habilidad de ORCO
        # Comer carne podrida
        # 50% de sumar o restar stats y vida
        if self.nombre == "Orco":
            print(f"\n{self.nombre} come carne podrida.")
            if random.randint(1, 2) == 1:
                print("\nLa carne estaba en buen estado!")
                time.sleep(1)
                print(f"\n{self.nombre} se siente más fuerte que antes!")
                self.vida += 25
                self.ataque += 20
                self.defensa += 20
                print(f"\n> Nombre: {self.nombre}           > Vida: {self.vida} (+25)           > Ataque: {self.ataque} (+20)            > Defensa: {self.defensa} (+20)")
            else:
                print("\nLa carne estaba en mal estado...")
                time.sleep(1)
                print(f"\n{self.nombre} se ha mareado y ha vomitado!")
                self.vida -= 25
                self.ataque -= 20
                self.defensa -= 20
                if self.ataque <= 0:
                    self.ataque = 1
                if self.defensa <= 0:
                    self.defensa = 1
                print(f"\n> Nombre: {self.nombre}           > Vida: {self.vida} (-25)           > Ataque: {self.ataque} (-20)            > Defensa: {self.defensa} (-20)")

        # Habilidad de Esqueleto
        # Tirar un hueso a la cara
        # 50% de activar la habilidad (del 10% de activación del método)
        # 50% de hacer daño extra en el turno
        if self.nombre == "Esqueleto" and random.randint(1, 2) == 1:
            print(f"\n{self.nombre} te tira un hueso a la cara! Esta gente no respeta a nadie!")
            if random.randint(1, 2) == 1:
                print("\nHa acertado el golpe!")
                golpe = random.randint(10,20)
                print(f"\nHace {golpe} puntos de daño.")
                objetivo.quitar_vida(golpe)
            else:
                print("\nHa fallado el golpe!")

        # Habilidad de No-muerto
        # Tirar un hueso a la cara
        # 50% de activar la habilidad (del 10% de activación del método)
        # 50% de sumar o restar stats y vida
        if self.nombre == "No-muerto" and random.randint(1, 1000) == 1:
            print(f"\n{self.nombre} se ha muerto solo!")
            print(f"(parece ser que tan No-muerto no era...)")            
            self.vida = 0

        # Habilidad de Goblin
        # Construye una torreta temporal de 1 turno
        # 25% de activar la habilidad (del 10% de activación del método)
        # Ataca al jugador con entre 30 y 40 puntos de daño
        if self.nombre == "Goblin" and random.randint(1, 4) == 1:
            print(f"\n{self.nombre} ha construido una torreta automática!")
            torreta = random.randint(30, 40)
            print(f"\nHace {torreta} puntos de daño.")      
            objetivo.quitar_vida(torreta)

        # Habilidad de Troll
        # Golpea fuertemente el suelo y aturde al jugador 1 turno
        # 25% de activar la habilidad (del 10% de activación del método)
        if self.nombre == "Troll" and random.randint(1, 4) == 1:
            print(f"\n{self.nombre} ha golpeado el suelo con mucha fuerza!")
            time.sleep(1)
            print(f"\n{objetivo.nombre} ha caído al suelo.")
            objetivo.aturdido = True


        # Habilidad de Bandido
        # Roba stats al jugador
        # 20% de activar la habilidad (del 10% de activación del método)
        if self.nombre == "Bandido" and random.randint(1, 5) == 1:
            print(f"\n{self.nombre} usa la habilidad steal y roba algunas posesiones de {objetivo.nombre}.")
            time.sleep(1)
            print(f"\n{objetivo.nombre} ha perdido habilidades")
            objetivo.vida -= 25
            objetivo.ataque -= 20
            objetivo.defensa -= 20
            if objetivo.ataque <= 0:
                objetivo.ataque = 1
            if objetivo.defensa <= 0:
                objetivo.defensa = 1

        # Habilidad de Lobo salvaje
        # Ataca al jugador con una mordida
        # 50% de activar la habilidad (del 10% de activación del método)
        # Muerde al jugador con entre 20 y 40 puntos de daño
        # También hay un 20% de probabilidades de que si muerde, infecte al jugador
        if self.nombre == "Lobo salvaje" and random.randint(1, 2) == 1:
            print(f"\n{self.nombre} ha mordido a {objetivo.nombre}!")
            mordida = random.randint(20, 40)
            print(f"\nHace {mordida} puntos de daño.")      
            objetivo.quitar_vida(mordida)
            if random.randint(1, 5) == 1:
                print(f"\nA {objetivo.nombre} se le ha infectado la mordida!")
                mordida = random.randint(10, 20)
                print(f"\nSufre {mordida} puntos de daño.")      
                objetivo.quitar_vida(mordida)

        # Habilidad de Bruja
        # Puede curarse o atacar al rival
        # 50% de activar una de las habilidades (del 10% de activación del método)
        # La primera se cura con una poción
        # Si se activa la segunda, un 90% de atacar al rival y 10% de subir sus stats
        if self.nombre == "Bruja":
            if random.randint(1, 2) == 1:
                print(f"\n{self.nombre} se ha tomado una poción.")
                time.sleep(1)
                recuperacion_vida = random.randint(20, 40)
                self.vida += recuperacion_vida
                print(f"\nHa recuperado {recuperacion_vida} puntos de vida.")
            else:
                print(f"\n{self.nombre} lancha un hechizo.")
                time.sleep(1)
                if random.randint(1, 10) == 1:
                    print(f"\n{self.nombre} utiliza rayo.")
                    rayo = random.randint(10, 30)
                    print(f"\n{objetivo.nombre} sufre {rayo} puntos de daño.")      
                    objetivo.quitar_vida(rayo)
                else:
                    defensa_sube = random.randint(10, 40)
                    self.defensa += defensa_sube
                    print(f"\nLa defensa de {self.nombre} sube {defensa_sube} puntos.")
                    time.sleep(1)


        # Habilidad de Zombie
        # Ataca al jugador con una mordida
        # 50% de activar la habilidad (del 10% de activación del método)
        # Muerde al jugador con entre 20 y 40 puntos de daño
        # También baja las estadísticas de ataque y defensa entre 5 y 10
        if self.nombre == "Zombie" and random.randint(1, 2) == 1:
            print(f"\n{self.nombre} ha mordido a {objetivo.nombre}!")
            mordida = random.randint(20, 40)
            print(f"\nHace {mordida} puntos de daño.")      
            objetivo.quitar_vida(mordida)
            print(f"\nLas estadísticas de {objetivo.nombre} han bajado!")
            objetivo.ataque -= random.randint(5, 10)
            objetivo.defensa -= random.randint(5, 10)
            if objetivo.ataque <= 0:
                objetivo.ataque = 1
            if objetivo.defensa <= 0:
                objetivo.defensa = 1
            objetivo.evasion -= random.randint(5, 10)
            if objetivo.evasion <= 0:
                objetivo.evasion = 1


        # Habilidad de Soldado corrupto
        # Sube la evasión de enemigo
        # 40% de activar la habilidad (del 10% de activación del método)
        # Muerde al jugador con entre 20 y 40 puntos de daño
        # También hay un 20% de probabilidades de que si muerde, infecte al jugador
        if self.nombre == "Soldado corrupto" and random.randint(1, 10) <= 4:
            print(f"\n{self.nombre} está aumentando su velocidad.")
            sube_evasion = random.randint(2, 5)
            self.evasion += sube_evasion
            print(f"\n{self.nombre} sube su evasión!")
            if self.evasion >= 100:
                self.evasion = 99
                print(f"\n{self.nombre} no puede subir más su evasión.")
            else:
                print(f"\n{self.nombre} sube su evasión!")

        time.sleep(1)








