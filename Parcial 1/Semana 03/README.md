# Semana 03
# Comparación entre Programación Tradicional y Programación Orientada a Objetos (POO)

**Estudiante:** [CRISTHIAN ANDRES CUCALON ALVEAR]  
**Asignatura:** Programación Orientada a Objetos - Semana 3

## Descripción de los Programas Desarrollados

Este repositorio contiene dos implementaciones en Python de un sistema básico de gestión de mascotas (registro y visualización de nombre, especie y edad) bajo dos paradigmas distintos:

1. **Programación Tradicional (`programacion_tradicional/tradicional.py`):**  
   Resuelve el problema de manera secuencial y estructurada mediante funciones independientes (`registrar_mascota` y `mostrar_informacion`) y variables locales. Los datos viajan entre funciones a través de estructuras simples (diccionarios) sin utilizar clases ni objetos.

2. **Programación Orientada a Objetos (`programacion_poo/`):**  
   Modulariza el sistema separando la definición de la entidad en `mascota.py` (clase `Mascota`) y su ejecución en `main.py`. Encapsula los datos (atributos `nombre`, `especie`, `edad`) y el comportamiento (métodos `mostrar_informacion()` y `hacer_sonido()`) dentro de una misma unidad lógica, permitiendo instanciar múltiples objetos independientes.

## Reflexión sobre las Diferencias Encontradas en la tarea semana 03

* **Organización y Modularidad:** En la programación tradicional, los datos y las funciones que los manipulan están separados; si el programa crece, mantener el flujo de variables se vuelve complejo. En POO, el código se organiza alrededor de objetos reales, separando responsabilidades en distintos archivos (`mascota.py` y `main.py`), lo que facilita el mantenimiento.
* **Reutilización de Código:** En el enfoque tradicional, manejar múltiples mascotas requiere crear listas o repetir llamadas de captura manualmente. Con POO, una vez definida la clase `Mascota`, crear decenas de mascotas distintas (`mascota_1`, `mascota_2`, etc.) es tan sencillo como instanciar nuevos objetos a partir del mismo molde.
* **Abstracción y Escalabilidad:** La POO permite modelar comportamientos propios de la entidad (como el método `hacer_sonido()`) directamente ligados a sus atributos, logrando un código más intuitivo, limpio y fácil de escalar si en el futuro se desean agregar nuevas características (como vacunas o historial médico).