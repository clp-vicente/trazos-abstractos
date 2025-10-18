from PIL import Image, ImageDraw
import noise
import argparse
import sys
import math
import random
import colorsys
import time

def hex_a_rgb(hex_color):
    hex_color = hex_color.lstrip('#')
    if len(hex_color) != 6:
        raise ValueError("el color hexadecimal debe tener 6 caracteres.")
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

def generar_paleta_armoniosa(n_colores=6, color_base_hex=None):
    paleta_rgb = []
    if color_base_hex:
        try:
            r, g, b = hex_a_rgb(color_base_hex)
            h, s, v = colorsys.rgb_to_hsv(r / 255.0, g / 255.0, b / 255.0)
            matiz_inicial, saturacion_base, valor_base = h, s, v
        except ValueError as e:
            print(f"error: color hexadecimal no valido {e}", file=sys.stderr)
            sys.exit(1)
    else:
        matiz_inicial = random.random()
        saturacion_base = random.uniform(0.6, 0.9)
        valor_base = random.uniform(0.7, 0.9)

    for i in range(n_colores):
        matiz = (matiz_inicial + i * (1.0 / n_colores)) % 1.0
        saturacion_actual = max(0.4, min(1.0, saturacion_base + random.uniform(-0.15, 0.15)))
        valor_actual = max(0.5, min(1.0, valor_base + random.uniform(-0.1, 0.1)))
        rgb_flotante = colorsys.hsv_to_rgb(matiz, saturacion_actual, valor_actual)
        paleta_rgb.append(tuple(int(c * 255) for c in rgb_flotante))
        
    return paleta_rgb

def generar_imagen_con_ruido(ancho, alto, nombre_archivo, colores_rgb, pixel_size, num_espirales_arg=None):
    imagen = Image.new("RGB", (ancho, alto))
    draw = ImageDraw.Draw(imagen)

    if num_espirales_arg is not None:
        num_espirales = num_espirales_arg
    else:
        num_espirales = random.randint(0, 8)

    espirales = []
    phi = (1 + math.sqrt(5)) / 2
    b_fibonacci = 2 * math.log(phi) / math.pi

    margin_x = ancho // 5
    margin_y = alto // 5

    for _ in range(num_espirales):
        espirales.append({
            'origen_x': random.randint(margin_x, ancho - margin_x),
            'origen_y': random.randint(margin_y, alto - margin_y),
            'crecimiento': random.uniform(b_fibonacci * 0.5, b_fibonacci * 1.5) * random.choice([-1, 1]),
            'densidad': random.uniform(5.0, 15.0)
        })
    
    if num_espirales > 0:
        print(f"generando imagen con {num_espirales} espirales")

    escala = random.uniform(10.0, 40.0)
    octavas = 5
    persistencia = 0.5
    lacunaridad = 2.0
    semilla = random.randint(0, 100)

    for y in range(0, alto, pixel_size):
        for x in range(0, ancho, pixel_size):
            
            if not espirales:
                nx = x / ancho
                ny = y / alto
                valor_final = noise.pnoise2(nx * escala, ny * escala, octaves=octavas, base=semilla)
            else:
                valor_final_combinado = 0.0
                for espiral in espirales:
                    dx = x - espiral['origen_x']
                    dy = y - espiral['origen_y']
                    distancia = math.sqrt(dx**2 + dy**2)
                    
                    if distancia == 0:
                        distancia = 1

                    angulo = math.atan2(dy, dx)
                    nx = x / ancho
                    ny = y / alto
                    valor_ruido = noise.pnoise2(nx * escala, ny * escala, octaves=octavas, base=semilla)

                    valor_espiral = math.sin(
                        (math.log(distancia) - espiral['crecimiento'] * angulo) * espiral['densidad'] +
                        valor_ruido * math.pi * 2
                    )
                    valor_final_combinado += valor_espiral
                
                valor_final = valor_final_combinado / len(espirales)

            valor_mapeado = (valor_final + 1) / 2
            indice = min(int(valor_mapeado * len(colores_rgb)), len(colores_rgb) - 1)
            color_pixel = colores_rgb[indice]
            
            draw.rectangle([x, y, x + pixel_size, y + pixel_size], fill=color_pixel)

    imagen.save(nombre_archivo)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("color_hex", nargs='?', default=None)
    parser.add_argument("--palette", type=str, default=None)
    parser.add_argument("--pixel-size", type=int, default=2)
    parser.add_argument("--ancho", type=int, default=720)
    parser.add_argument("--alto", type=int, default=720)
    parser.add_argument("--num-espirales", type=int, default=None)
    args = parser.parse_args()

    if args.palette:
        try:
            colores_hex = args.palette.split('-')
            paleta = [hex_a_rgb(c) for c in colores_hex]
            print(f"usando paleta personalizada: {paleta}")
        except ValueError as e:
            print(f"error en la paleta personalizada: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        num_colores = 6
        paleta = generar_paleta_armoniosa(n_colores=num_colores, color_base_hex=args.color_hex)
        if args.color_hex:
            print(f"paleta de {num_colores} colores generada a partir de {args.color_hex}: {paleta}")
        else:
            print(f"paleta aleatoria de {num_colores} colores generada: {paleta}")

    timestamp = int(time.time())
    nombre_archivo = f"imagen_{timestamp}.png"

    generar_imagen_con_ruido(args.ancho, args.alto, nombre_archivo, paleta, args.pixel_size, args.num_espirales)
    
    print(f"imagen guardada como '{nombre_archivo}'")