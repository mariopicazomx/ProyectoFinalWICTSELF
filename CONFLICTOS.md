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

[Qué harías distinto la próxima vez para evitar o resolver más rápido este tipo
de conflicto — por ejemplo, hacer `git pull` antes de empezar a trabajar en una
rama, o coordinar quién toca qué archivo cuando dos ramas parten del mismo punto.]
