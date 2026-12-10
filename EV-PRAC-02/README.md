# Cómo compilar el PDF de la evaluación

1. Abre PowerShell en la carpeta del repositorio donde están `EV-PRAC-02.tex` y `membrete.png`.
2. Con Tectonic disponible en la terminal, ejecuta:

   ```powershell
   tectonic EV-PRAC-02.tex
   ```

El comando vuelve a generar `EV-PRAC-02.pdf` en la misma carpeta y reemplaza la copia existente. La primera compilación puede requerir conexión a Internet para descargar paquetes.

## Compilar con pdfLaTeX

Si tienes MiKTeX o TeX Live, también puedes ejecutar estos comandos desde la misma carpeta. La segunda pasada actualiza el total de páginas del pie de página.

```powershell
pdflatex -interaction=nonstopmode -halt-on-error EV-PRAC-02.tex
pdflatex -interaction=nonstopmode -halt-on-error EV-PRAC-02.tex
```

