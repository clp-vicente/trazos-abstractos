### generador de imágenes

un script de python para generar imagenes con ruido perlin y espirales fibonacci (golden ratio)

### funciones

- genera paletas de colores al azar, o si le das un color base, crea una paleta que combine.
- también le puedes pasar tu propia paleta de colores si quieres. la idea de esta funcion esta basada en las paletas de colores de coolors.co, para que puedas copiar y pegar la ultima parte de la url
- usa ruido perlin pa que las formas se vean más orgánicas.
- le puedes cambiar el tamaño del pixel, para que quede más o menos abstracto.
- puedes cambiarle el ancho y el alto a la imagen.

### como se usa

1. **instalar las librerías**

   necesitas tener `pillow` y `noise`. si estas usando un entorno virtual (ojalá que sí), solo tienes que correr esto:
   ```bash
   pip install Pillow noise
   ```

2. **correr el script**

   abre una terminal y usa `python imggen.py` con los argumentos que quieras.

   - **una imagen aleatoria:**
     ```bash
     python imggen.py
     ```

   - **con un color base para la paleta (en hexadecimal):**
     ```bash
     python imggen.py 4a90e2
     ```

   - **con una paleta que tú elijas (colores hexadecimales separados por guión):**
     ```bash
     python imggen.py --palette "264653-2a9d8f-e9c46a-f4a261-e76f51"
     ```

   - **parametro para cambiar el porte del píxel:**
     ```bash
     python imggen.py --pixel-size 10
     ```

   - **parametro para cambiar el tamaño de la imagen:**
     ```bash
     python imggen.py --ancho 1920 --alto 1080
     ```

   - **parametro para decirle cuántas espirales quieres:**
     ```bash
     python imggen.py --num-espirales 3
     ```

### ejemplos

- `python imggen.py` (genera una imagen aleatoria)
- `python imggen.py 0077be --pixel-size 8` (una imagen con tonos azules y pixeles grandes)
- `python imggen.py --palette "606c38-283618-fefae0-dda15e-bc6c25" --ancho 1920 --alto 1080` (una panoramica con colores tipo tierra)