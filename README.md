# ISR401-ChavarriaTahiny

Repositorio personal de **Chavarría Cuenca Tahiny Mel** para **Ingeniería de Requerimientos (ISR-401)**, cuarto nivel, paralelo B, Universidad Técnica Estatal de Quevedo.

**Docente** — Gleiston Cicerón Guerrero Ulloa, PhD.

## Contenido

| Carpeta | Actividad | Fuente principal | PDF |
| --- | --- | --- | --- |
| [FORM-TL-01](FORM-TL-01/) | Taller formativo de tipos de requisitos | [main.tex](FORM-TL-01/documento/main.tex) | [main.pdf](FORM-TL-01/documento/main.pdf) |
| [TA-IND-01](TA-IND-01/) | Análisis de requisitos de PayPal con ISO/IEC/IEEE 29148 | [main.tex](TA-IND-01/main.tex) | [main.pdf](TA-IND-01/main.pdf) |
| [EV-PRAC-01](EV-PRAC-01/) | Transcripción de la prueba práctica de la Unidad I | [EVPractica.tex](EV-PRAC-01/EVPractica.tex) | [EV_Practica.pdf](EV-PRAC-01/EV_Practica.pdf) |
| [TA-IND-02](TA-IND-02/) | Priorización con MoSCoW, Kano y votación ponderada para la recepción documental de solicitudes de microcrédito | [main.tex](TA-IND-02/main.tex) | [main.pdf](TA-IND-02/main.pdf) |

### Archivos de apoyo

| Ruta | Contenido |
| --- | --- |
| [FORM-TL-01/documento/referencias.bib](FORM-TL-01/documento/referencias.bib) | Bibliografía del taller formativo. |
| [TA-IND-01/referencias.bib](TA-IND-01/referencias.bib) y [TA-IND-01/figuras](TA-IND-01/figuras/) | Bibliografía y capturas de inicio, envío y actividad de PayPal. |
| [EV-PRAC-01/Evidencias](EV-PRAC-01/Evidencias/) | Cuatro fotografías de las hojas de la prueba práctica. |
| [TA-IND-02/funcionales.tex](TA-IND-02/funcionales.tex) y [TA-IND-02/calidad.tex](TA-IND-02/calidad.tex) | Catálogo de requisitos funcionales y de calidad. |
| [TA-IND-02/moscow.tex](TA-IND-02/moscow.tex) y [TA-IND-02/preguntas.tex](TA-IND-02/preguntas.tex) | Clasificación MoSCoW y preguntas funcionales y disfuncionales de Kano. |
| [TA-IND-02/referencias.bib](TA-IND-02/referencias.bib) | Bibliografía del informe de priorización. |
| [TA-IND-02/datos](TA-IND-02/datos/) | CSV del ejercicio simulado, script de cálculo, archivos derivados y tabla LaTeX de resultados. |
| [TA-IND-02/evidencias/MANIFIESTO.md](TA-IND-02/evidencias/MANIFIESTO.md) | Manifiesto de la simulación y huellas SHA-256 de los CSV. |

## Compilación

### Preparar el repositorio

```sh
git clone https://github.com/TahinyMel/ISR401-ChavarriaTahiny.git
cd ISR401-ChavarriaTahiny
```

Cada bloque siguiente parte de la raíz del repositorio. Para cambiar de actividad, vuelva a esa carpeta antes de ejecutar el siguiente bloque. Conserve las subcarpetas y la capitalización de los nombres.

- Para **FORM-TL-01**, **TA-IND-01** y **EV-PRAC-01**, use TeX Live o MiKTeX con `pdflatex` y los paquetes declarados en cada fuente. FORM-TL-01 requiere BibTeX y el estilo `IEEEtran.bst`. TA-IND-01 requiere Biber y `biblatex-ieee`.
- Para **TA-IND-02**, use Tectonic. Puede requerir conexión en la primera ejecución para descargar recursos. Python 3 se usa para regenerar los resultados y el script emplea solo la biblioteca estándar.

### FORM-TL-01

```sh
cd FORM-TL-01/documento
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

Salida en `FORM-TL-01/documento/main.pdf`.

### TA-IND-01

```sh
cd TA-IND-01
pdflatex -interaction=nonstopmode -halt-on-error main.tex
biber main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

Salida en `TA-IND-01/main.pdf`. Consulte el [README de TA-IND-01](TA-IND-01/README.md) para ver las dependencias del informe.

### EV-PRAC-01

```sh
cd EV-PRAC-01
pdflatex -interaction=nonstopmode -halt-on-error -jobname=EV_Practica EVPractica.tex
pdflatex -interaction=nonstopmode -halt-on-error -jobname=EV_Practica EVPractica.tex
```

Salida en `EV-PRAC-01/EV_Practica.pdf`. La segunda pasada actualiza las referencias de página.

### TA-IND-02

```sh
cd TA-IND-02
python datos/calcular.py
tectonic --keep-logs main.tex
```

Salida en `TA-IND-02/main.pdf`. Tectonic ejecuta BibTeX automáticamente con el estilo IEEEtran. Use `python3` o `py -3` si ese es el comando de Python de su equipo. El cálculo puede omitirse si se compila con el archivo `datos/resultados.tex` ya incluido. Para reproducirlo y verificar sus salidas, consulte el [README de datos](TA-IND-02/datos/README.md).

Al terminar, abra el PDF en la ruta indicada y compruebe que las referencias, tablas e imágenes correspondientes se muestren correctamente.


