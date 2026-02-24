# Battle Game - Juego por turnos en Python

Este es un pequeño proyecto personal en Python que implementa un **juego de combate por turnos**. La idea surgió como ejercicio de programación orientada a objetos y manejo de estados, con un enfoque en la lógica de combate, habilidades y persistencia de partidas.

Aunque es un proyecto sencillo, muestra varios conceptos importantes de programación y es completamente funcional desde la consola.

---

## Características principales

- Creación de personajes con clases diferenciadas:
  - **Guerrero**: fuerte y resistente, con habilidades especiales y pociones.
  - **Mago**: usa magia para curarse, atacar y lanzar hechizos potentes.
- Sistema de combate por turnos:
  - Ataques normales y habilidades especiales con cooldowns.
  - Probabilidades de crítico, evasión y efectos de estado.
- Enemigos variados:
  - Cada enemigo tiene estadísticas y habilidades únicas.
  - Aleatoriedad en aparición de enemigos y comportamiento en combate.
- Persistencia de partidas:
  - Guardado y carga de personajes usando archivos JSON.
  - Permite continuar el juego desde donde se dejó.
- Visualización de estadísticas durante el juego para seguimiento fácil del estado del personaje y enemigos.
- Uso de **programación orientada a objetos (OOP)**:
  - **Herencia** para diferenciar personajes (`Guerrero`, `Mago`) y armas.
  - Métodos y atributos específicos por clase.
- **Modularidad**:
  - Código separado en `player.py`, `enemy.py` y `gamecontroller.py`.
  - Facilita mantenimiento, lectura y escalabilidad del proyecto.

---

## Cómo jugar

1. Clonar el repositorio:
   ```
   git clone <URL_DEL_REPOSITORIO>
   ```
2. Ejecutar el juego:
   ```
   python main.py
   ```
3. Seguir las instrucciones en pantalla:
   - Elegir un personaje.
   - Participar en combates por turnos.
   - Usar habilidades y pociones según convenga.
   - Guardar automáticamente los progresos del personaje.

---

## Notas sobre el proyecto

- Este proyecto es **un juego de consola pequeño**, pensado para demostrar habilidades de Python y programación orientada a objetos.
- El comportamiento de los enemigos y el resultado de los ataques incluye **aleatoriedad**, lo que hace que cada partida sea diferente.
- Todas las decisiones de diseño, incluyendo la lógica de combate y habilidades, fueron hechas con fines de aprendizaje y práctica.
- Se han aplicado técnicas de OOP como herencia, encapsulamiento y modularidad, mostrando buenas prácticas en el diseño de un proyecto estructurado.

---

## Posibles mejoras futuras

- Crear una **interfaz gráfica** para mejorar la experiencia de usuario.
- Añadir **más tipos de enemigos y habilidades**.
- Implementar un **sistema de niveles de enemigos** para mayor desafío.
- Añadir **tests automáticos** para asegurar que la lógica funciona correctamente.
- Mejorar la **gestión de inventario y armas**.
- Añadir **concurrencia en el guardado de partida**, para optimizar la persistencia sin interrumpir la jugabilidad.

---

Este proyecto refleja mi interés y habilidades en Python, programación orientada a objetos y lógica de juegos. Es un ejemplo de cómo puedo diseñar y estructurar un proyecto completo, aunque pequeño, y servir como base para proyectos más complejos en el futuro.