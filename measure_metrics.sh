#!/bin/bash
# Uso: ./measure_metrics.sh nombre_del_archivo.csv

OUTPUT_FILE=$1
echo "Timestamp,Container,CPU_Percent,Memory_Usage" > $OUTPUT_FILE

echo "Iniciando recolección de métricas en $OUTPUT_FILE..."
echo "Presiona CTRL+C para detener."

while true; do
    # Obtiene fecha actual
    TS=$(date +%H:%M:%S)
    
    # Pide a docker las estadísticas instantáneas de TODOS los contenedores activos
    # Formato limpio para CSV
    docker stats --no-stream --format "{{.Name}},{{.CPUPerc}},{{.MemUsage}}" | while read line; do
        # Limpia caracteres raros y guarda
        echo "$TS,$line" >> $OUTPUT_FILE
    done
    
    # Espera 1 segundo antes de la siguiente muestra (Alta Resolución)
    sleep 1
done
