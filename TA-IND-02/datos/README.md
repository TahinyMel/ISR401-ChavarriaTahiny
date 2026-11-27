# TA-IND-02 · Reproducción de los cálculos

Esta carpeta contiene los datos simulados de Kano, votación ponderada y MoSCoW para el caso de recepción documental de solicitudes de microcrédito. El script genera los archivos de resultados y la tabla que se incorpora al informe.

## 1. Preparar el entorno

Instale Git y Python 3. El script usa únicamente la biblioteca estándar de Python. Si también va a compilar el informe LaTeX, instale Tectonic.

Desde una terminal, clone el repositorio y entre en la carpeta de la actividad:

```sh
git clone https://github.com/TahinyMel/ISR401-ChavarriaTahiny.git
cd ISR401-ChavarriaTahiny/TA-IND-02
python --version
```

Si ya tiene el repositorio clonado, abra directamente la carpeta `TA-IND-02`. Si el comando se llama `python3`, úselo en lugar de `python`. En Windows también puede usar `py -3` si tiene instalado ese lanzador.

## 2. Identificar los archivos de entrada

| Archivo | Contenido |
| --- | --- |
| `datos/kano.csv` | Cinco perfiles simulados, cada uno con ocho pares de respuestas funcionales y disfuncionales en una escala de 1 a 5. |
| `datos/votacion.csv` | Tres papeletas simuladas. Cada fila distribuye 100 puntos enteros no negativos entre los 20 requisitos. |
| `datos/moscow.csv` | Los 20 requisitos con su categoría MoSCoW y el esfuerzo estimado en jornadas. |

Si se editan los CSV, conserve los encabezados, los identificadores y el separador de coma. Cada par de Kano se registra una sola vez por perfil y característica. Cada papeleta ocupa una fila y debe incluir los 20 valores, con ceros explícitos donde corresponda.

## 3. Ejecutar el cálculo

Desde `TA-IND-02`, ejecute:

```sh
python datos/calcular.py
```

Si su terminal ya está dentro de `TA-IND-02/datos`, el comando equivalente es `python calcular.py`. El script lee los tres CSV y vuelve a escribir en `datos/` los siguientes archivos:

| Salida | Qué contiene |
| --- | --- |
| `kano_pares.csv` | Respuestas y categoría Kano de cada par. |
| `kano_frecuencias.csv` | Frecuencias, categorías modales con empates y rangos de las otras técnicas para las ocho características. |
| `comparacion.csv` | Puntaje de cada requisito, rangos medios de MoSCoW y votación, y diferencia entre rangos. |
| `spearman.csv` | Número de requisitos comparados y coeficiente de correlación. |
| `resultados.tex` | Resumen y tabla que carga el archivo principal del informe. |

## 4. Verificar los resultados

Con los datos del repositorio, deben obtenerse 40 pares clasificados, 8 filas de frecuencias, 20 requisitos ordenados con **300 puntos en total** y un coeficiente de Spearman de **0,6441** redondeado. La terminal también muestra **45/93** jornadas Must para el catálogo y **45/87** para la ventana MoSCoW.

Si el script informa un error, revise el CSV indicado. Compruebe que las respuestas Kano estén entre 1 y 5 y que cada papeleta sume 100 puntos. Vuelva a ejecutar el cálculo después de corregir el archivo de entrada.

## 5. Actualizar el PDF

Una vez regenerado `datos/resultados.tex`, ejecute desde `TA-IND-02`:

```sh
tectonic --keep-logs main.tex
```

Abra `main.pdf` y compruebe que la sección de resultados muestre cinco cuestionarios simulados, tres papeletas simuladas y el mismo coeficiente que `datos/spearman.csv`. El [README principal](../README.md) detalla la compilación del informe y la bibliografía.


