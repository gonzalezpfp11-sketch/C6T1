# IMPORTACIÓN DE LIBRERÍAS

import random      # Para simular sensores
import datetime    # Para obtener la hora actual

# ==========================================================
# PROBLEMA 1: CONTROL DE TEMPERATURA EN UN EDIFICIO
# ==========================================================

# FUNCIÓN
# Lee los sensores de temperatura de cada zona y DEVUELVE
# un diccionario con los valores medidos

def leer_sensores_temperatura(zonas):

    sensores = {}

    for zona in zonas:
        sensores[zona] = random.uniform(18, 30)
    return sensores

# FUNCIÓN
# Calcula la temperatura óptima y DEVUELVE el valor
# dependiendo de la hora, ocupación y clima externo

def calcular_temperatura_optima(hora, ocupacion, clima_externo):

    if ocupacion:
        base = 22
    else:
        base = 25
    if clima_externo < 15:
        base += 2
    elif clima_externo > 30:
        base -= 2
    if hora >= 22 or hora <= 6:
        base -= 1
    return base

# PROCEDIMIENTO
# Ajusta el sistema de climatización. No devuelve valores,
# solo ejecuta acciones.

def ajustar_climatizacion(zona, temp_actual, temp_optima):

    if temp_actual < temp_optima:
        print(f"Zona {zona}: Activar calefacción")
    elif temp_actual > temp_optima:
        print(f"Zona {zona}: Activar refrigeración")
    else:
        print(f"Zona {zona}: Temperatura correcta")


# FUNCIÓN
# Analiza el consumo energético y DEVUELVE el promedio

def registrar_consumo(consumos):

    promedio = sum(consumos) / len(consumos)
    print("Consumo promedio:", promedio)
    return promedio


# ==========================================================
# PROBLEMA 2: GESTIÓN DE INVENTARIO
# ==========================================================

inventario = {}

# FUNCIÓN
# Registra la entrada de productos y DEVUELVE el nuevo stock

def registrar_entrada(producto, cantidad):
    inventario[producto] = inventario.get(producto, 0) + cantidad
    return inventario[producto]

# FUNCIÓN
# Registra la salida de productos y DEVUELVE el nuevo stock

def registrar_salida(producto, cantidad):
    if producto in inventario:
        inventario[producto] -= cantidad
    return inventario.get(producto, 0)

# PROCEDIMIENTO
# Calcula el nivel óptimo de inventario

def calcular_nivel_optimo(demanda_promedio, tiempo_reposicion):
    nivel = demanda_promedio * tiempo_reposicion
    print("Nivel óptimo de inventario:", nivel)


# FUNCIÓN
# Genera una alerta si el inventario está bajo y DEVUELVE
# True o False

def generar_alerta(producto, nivel_optimo):

    if inventario.get(producto, 0) < nivel_optimo:
        print(f"⚠ Reabastecer {producto}")
        return True
    return False


# ==========================================================
# PROBLEMA 3: VEHÍCULO AUTÓNOMO
# ==========================================================

# FUNCIÓN
# Lee los sensores del vehículo y DEVUELVE los datos

def leer_sensores_vehiculo():

    datos = {
        "distancia_frontal": random.uniform(1, 50),
        "distancia_lateral": random.uniform(1, 50)
    }

    return datos

# PROCEDIMIENTO
# Calcula la ruta óptima entre origen y destino

def calcular_ruta_optima(origen, destino):
    print(f"Calculando ruta desde {origen} hasta {destino}")


# FUNCIÓN
# Detecta obstáculos y DEVUELVE True si existe peligro

def detectar_obstaculo(distancia):

    if distancia < 5:
        print("⚠ Obstáculo detectado")
        return True
    return False


# PROCEDIMIENTO
# Ajusta la velocidad del vehículo según el tráfico

def ajustar_velocidad(trafico):

    if trafico == "alto":
        velocidad = 30
    elif trafico == "medio":
        velocidad = 50
    else:
        velocidad = 80
    print("Velocidad ajustada:", velocidad)


# ==========================================================
# PROBLEMA 4: OPTIMIZACIÓN DE PRODUCCIÓN
# ==========================================================

# FUNCIÓN
# Monitorea el estado de las máquinas y DEVUELVE resultados

def monitorear_maquinas(maquinas):

    estados = {}
    for m in maquinas:
        estados[m] = random.choice(["operativa", "mantenimiento"])
    return estados

# PROCEDIMIENTO
# Planifica mantenimiento preventivo

def planificar_mantenimiento(estados):

    for maquina, estado in estados.items():
        if estado == "mantenimiento":
            print(f"Programar mantenimiento para {maquina}")


# FUNCIÓN
# Analiza rendimiento y DEVUELVE la eficiencia

def analizar_rendimiento(producido, tiempo):

    eficiencia = producido / tiempo
    print("Eficiencia:", eficiencia)
    return eficiencia

# PROCEDIMIENTO
# Ajusta la producción según la demanda

def ajustar_produccion(demanda, produccion_actual):

    if demanda > produccion_actual:
        print("Aumentar producción")
    else:
        print("Producción suficiente")


# ==========================================================
# PROBLEMA 5: SISTEMA DE RIEGO AUTOMATIZADO
# ==========================================================

# FUNCIÓN
# Lee sensores de humedad y DEVUELVE los valores

def leer_humedad_suelo(secciones):

    humedad = {}
    for s in secciones:
        humedad[s] = random.uniform(10, 60)
    return humedad

# FUNCIÓN
# Consulta el clima y DEVUELVE la condición meteorológica

def consultar_clima():

    return random.choice(["lluvia", "soleado", "nublado"])


# PROCEDIMIENTO
# Calcula la cantidad de riego necesaria

def calcular_riego_optimo(humedad, clima):

    if clima == "lluvia":
        agua = 0
    elif humedad < 30:
        agua = 20
    else:
        agua = 10
    print("Cantidad de riego:", agua)

# PROCEDIMIENTO
# Controla las válvulas de riego

def controlar_valvulas(seccion, agua):

    if agua > 0:
        print(f"Regando sección {seccion} con {agua} litros")
    else:
        print(f"No se requiere riego en {seccion}")


# PROGRAMA PRINCIPAL

if __name__ == "__main__":

    # Problema 1
    print("PROBLEMA 1: ")
    zonas = ["Oficina", "Sala", "Laboratorio"]
    sensores = leer_sensores_temperatura(zonas)

    hora = datetime.datetime.now().hour
    clima = 28

    for z in zonas:
        optima = calcular_temperatura_optima(hora, True, clima)
        ajustar_climatizacion(z, sensores[z], optima)
    print()

    # Problema 2
    print("PROBLEMA 2: ")
    registrar_entrada("Laptop", 50)
    registrar_salida("Laptop", 10)
    calcular_nivel_optimo(5, 3)
    generar_alerta("Laptop", 15)
    print()

    # Problema 3
    print("PROBLEMA 3: ")
    datos = leer_sensores_vehiculo()
    detectar_obstaculo(datos["distancia_frontal"])
    calcular_ruta_optima("A", "B")
    ajustar_velocidad("medio")
    print()

    # Problema 4
    print("PROBLEMA 4: ")
    maquinas = ["M1", "M2", "M3"]
    estados = monitorear_maquinas(maquinas)
    planificar_mantenimiento(estados)
    analizar_rendimiento(500, 10)
    print()

    # Problema 5
    print("PROBLEMA 5: ")
    secciones = ["A", "B", "C"]
    humedad = leer_humedad_suelo(secciones)
    clima = consultar_clima()

    for s in secciones:
        calcular_riego_optimo(humedad[s], clima)
        controlar_valvulas(s, 10)