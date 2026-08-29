# Conflicto de Git resuelto

## Contexto

- **Ramas involucradas:** `feature/env-vars` y `feature/conexion-logging`
- **Archivo en conflicto:** `conexion_bd.py`
- **Fecha:** YYYY-MM-DD

## Cómo se provocó

Describe qué cambiaste en cada rama sobre las mismas líneas del mismo archivo.
Ejemplo: en `feature/env-vars` se modificó `obtener_conexion()` para leer las
credenciales desde variables de entorno; en `feature/conexion-logging`, creada
también desde `main` sin haber hecho merge de la anterior, se modificaron esas
mismas líneas para agregar un mensaje de log antes de conectar.

## El error que mostró Git

```
Auto-merging conexion_bd.py
CONFLICT (content): Merge conflict in conexion_bd.py
Automatic merge failed; fix conflicts and then commit the result.
```

## Cómo se resolvió

1. Se abrió el archivo y se identificaron los marcadores `<<<<<<<`, `=======`, `>>>>>>>`.
2. Se decidió conservar [explica qué te quedaste de cada lado, o cómo combinaste
   ambos cambios — por ejemplo, la versión con variables de entorno más el mensaje
   de log agregado dentro de la misma función].
3. Se eliminaron los marcadores de conflicto.
4. Se probó que el código siguiera funcionando correctamente.
5. Se hizo `git add conexion_bd.py` y `git commit` para cerrar el merge.

## Lección aprendida

Este conflicto me sirvió para entender algo que en la teoría suena obvio, pero que uno solo aprende viviéndolo: cuando dos ramas parten del mismo punto y tocan las mismas líneas de un archivo, tarde o temprano Git te va a pedir que decidas tú qué se queda. No es un error del programa, es exactamente para lo que sirve el control de versiones.

Lo que más me costó no fue resolver el conflicto en sí —los marcadores <<<<<<<, ======= y >>>>>>> son bastante claros una vez que sabes qué significan—, sino entender por qué había pasado. Creé la segunda rama desde main sin traer primero los cambios que ya había fusionado, así que Git no tenía forma de saber que ambas modificaciones intentaban resolver algo parecido desde ángulos distintos.

De aquí en adelante pienso ser más cuidadoso con el orden en que trabajo mis ramas: hacer git pull o partir siempre desde la versión más reciente de main antes de empezar algo nuevo, y si sé que voy a tocar un archivo que otra rama también está modificando, mejor coordinar o fusionar más seguido en vez de dejar que las ramas se separen demasiado.
