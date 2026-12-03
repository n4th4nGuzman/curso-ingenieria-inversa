# Bitácora — <nombre de la muestra>

> Regla: cada afirmación lleva su **evidencia** y su **clase**:
> **Observación** (lo vi) · **Derivación** (lo calculé) · **Inferencia** (creo que… sin comprobar) · **Desconocido** (no sé).

## 0. Identificación

| Dato | Valor |
|---|---|
| Archivo | |
| Tamaño | |
| SHA-256 | |
| Fecha de inicio | |
| Entorno | (host / VM, sistema operativo) |
| Herramientas y versiones | (Ghidra x.y, JDK, Python, x64dbg…) |
| Alcance y permiso | (¿es de práctica, CTF o propio? ¿quién autoriza el análisis?) |

## 1. Triage

- Arquitectura / formato:
- ImageBase y entrada (RVA / VA):
- Secciones relevantes:
- Importaciones llamativas (anti-debug, red, archivos, cripto):
- Strings relevantes (con offset y VA):
- Comportamiento al ejecutar (en la VM, sin depurador):

## 2. Hallazgos

| Dirección (VA) | Nombre que le puse | Qué hace | Evidencia (dónde lo vi) | Clase |
|---|---|---|---|---|
| | | | | Observación / Derivación / Inferencia |

## 3. Camino recorrido (cronología)

| Fecha | Qué probé | Qué pasó | Qué cambió en mi hipótesis |
|---|---|---|---|
| | | | |

## 4. Scripts y datos

| Archivo | Para qué sirve | Probado con | Resultado verificado en el programa real |
|---|---|---|---|
| | | | |

## 5. Pendientes (desconocidos)

- [ ] ¿…? — cómo lo resolvería:

## 6. Lecciones

- Error cometido → cómo evitarlo:
