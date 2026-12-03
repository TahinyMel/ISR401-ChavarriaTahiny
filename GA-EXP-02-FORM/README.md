# Coevaluaciones de exposición — ISR-401

En esta carpeta, [informes.tex](informes.tex) contiene las tres coevaluaciones y [informes.pdf](informes.pdf) es el PDF disponible para consulta. 

## Instrucciones de compilación

## Compilar en Overleaf

Este método funciona desde el navegador en Windows, macOS y Linux.

1. Descarga [informes.tex](informes.tex) y súbelo a un proyecto nuevo en Overleaf.
2. En **Settings → Compiler**, selecciona **pdfLaTeX** como compilador y **informes.tex** como documento principal.
3. Pulsa **Recompile**. Cuando aparezca el resultado, usa **Download PDF** para guardarlo.

## Compilar con Tectonic

Con [Tectonic instalado](https://tectonic-typesetting.github.io/en-US/install.html), abre una terminal dentro de la carpeta `GA-EXP-02-FORM` y ejecuta:

~~~sh
tectonic informes.tex
~~~

Este comando guarda `informes.pdf` en la misma carpeta y reemplaza el archivo de ese nombre si ya existe. La primera compilación puede requerir conexión a Internet para descargar paquetes y fuentes.

## Comprobar el resultado

El PDF debe tener **tres páginas**, una por equipo: **Grupo 4 — GNV**, **Danela Arteaga, Luis Paca y Roselyn Sánchez**, y **CNRV**, en ese orden. Si falla la compilación, comprueba primero que seleccionaste `informes.tex` y revisa el primer error que aparezca en Overleaf o en la terminal.


