# Sistema de Tolerancia a Fallas

Este proyecto implementa un sistema simple de tolerancia a fallas compuesto por dos componentes principales:

- **service.py**: Servicio que incrementa un contador periódicamente, guarda checkpoints y simula fallos aleatorios.
- **supervisor.py**: Supervisor que monitoriza el servicio, lo reinicia en caso de fallo y limita la cantidad de reinicios en un periodo de tiempo.

## Estructura de carpetas

```
Servicios/
    service.py
    supervisor.py
    logs/
    run/
        counter.txt
        service.pid
```

## Descripción de archivos

### service.py
- Incrementa un contador cada segundo.
- Guarda el valor del contador en `run/counter.txt` cada 5 iteraciones.
- Simula un fallo aleatorio (20% de probabilidad por iteración).
- Escribe su PID en `run/service.pid`.
- Registra eventos en `logs/service.log`.

### supervisor.py
- Inicia y monitoriza el servicio.
- Reinicia el servicio si detecta que ha caído.
- Limita los reinicios a 5 en una ventana de 30 segundos.
- Registra eventos en `logs/supervisor.log`.

## Ejecución

1. Ejecuta el supervisor:

   ```bash
   python supervisor.py
   ```

2. El supervisor iniciará automáticamente el servicio y lo reiniciará si falla.

## Notas
- Los logs de ambos procesos se guardan en la carpeta `logs/`.
- El contador se guarda en `run/counter.txt` y se recupera tras reinicio.
- El PID del servicio se guarda en `run/service.pid`.

## Requisitos
- Python 3.x

## Autor
- Proyecto académico para la materia "Tolerancia a Fallas".
