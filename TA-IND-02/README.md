# TA-IND-02 · Priorización de requisitos

# TA-IND-02 · Compilación y verificación del informe

**Estudiante** — Chavarría Cuenca Tahiny Mel  
**Asignatura** — Ingeniería de Requerimientos (ISR-401)  
**Caso** — Recepción documental de solicitudes de microcrédito, dominio 18.

## 1. Preparar el entorno

Se requiere Git para clonar el repositorio, Tectonic para compilar LaTeX y Python 3 para reproducir los cálculos. El script de Python utiliza la biblioteca estándar. La compilación se comprobó con Tectonic 0.17.0+20260731. En la primera ejecución se necesita conexión a Internet si Tectonic debe descargar su paquete de recursos.

Compruebe que los programas se ejecuten desde la terminal:

```sh
git --version
tectonic --version
python --version
```

Si el comando de Python se llama `python3`, úselo en los pasos siguientes. En Windows también puede usar `py -3` si está disponible.

El informe usa `article`, `babel` con español, `fontenc`, `inputenc`, `geometry`, `booktabs`, `tabularx`, `float`, `amsmath`, `hyperref` y el estilo bibliográfico `IEEEtran.bst`. Tectonic obtiene estos recursos de su paquete y ejecuta BibTeX automáticamente.

## 2. Obtener el código fuente

Abra una terminal en la carpeta donde quiera guardar el repositorio y ejecute:

```sh
git clone https://github.com/TahinyMel/ISR401-ChavarriaTahiny.git
cd ISR401-ChavarriaTahiny/TA-IND-02
```

Ejecute los pasos restantes dentro de `TA-IND-02`, donde se encuentra `main.tex`.

## 3. Reproducir los resultados

Ejecute:

```sh
python datos/calcular.py
```

El script lee `datos/kano.csv`, `datos/votacion.csv` y `datos/moscow.csv`. Los datos de Kano y votación corresponden a una simulación con cinco cuestionarios y tres papeletas. La salida esperada es **Spearman: 0,6441**. Se regeneran:

| Archivo | Contenido |
| --- | --- |
| `datos/kano_pares.csv` | Categoría de cada par de respuestas |
| `datos/kano_frecuencias.csv` | Frecuencias y empates por característica |
| `datos/comparacion.csv` | Totales de votación, rangos y diferencias |
| `datos/spearman.csv` | Tamaño del conjunto y coeficiente |
| `datos/resultados.tex` | Tabla y resumen que se incorporan al informe |

El paso puede omitirse para compilar el informe con los resultados guardados en el repositorio. Si falta `datos/resultados.tex`, ejecute primero el script.

## 4. Compilar el informe y la bibliografía

Desde `TA-IND-02`, ejecute:

```sh
tectonic --keep-logs main.tex
```

`main.tex` incorpora `funcionales.tex`, `calidad.tex`, `moscow.tex`, `preguntas.tex` y `datos/resultados.tex`. La bibliografía se genera desde `referencias.bib` con el estilo IEEEtran. Tectonic ejecuta BibTeX y las pasadas de LaTeX necesarias para resolver citas y números de tabla.

## 5. Verificar la salida

1. Abra `TA-IND-02/main.pdf`. La versión verificada del informe tiene ocho páginas.
2. Compruebe que las tablas sean legibles, que aparezcan las siete entradas bibliográficas y que las citas y referencias cruzadas se resuelvan sin signos de interrogación.
3. Compruebe que la tabla de resultados indique cinco cuestionarios y tres papeletas simuladas y que el coeficiente coincida con `datos/spearman.csv`.
4. Si falla la compilación, revise `main.log`. Si se informa que falta un archivo local, compruebe que abrió la terminal en `TA-IND-02` y que conserva la estructura de carpetas.

