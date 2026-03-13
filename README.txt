# Sistemas Modulares en Python

---

# Problema 1: Control de Temperatura en un Edificio Inteligente

Funciones:

leer_sensores_temperatura()
Obtiene las temperaturas actuales de cada zona mediante sensores.

calcular_temperatura_optima()
Determina la temperatura ideal considerando hora del día, ocupación y clima externo.

ajustar_climatizacion()
Envía señales al sistema HVAC para calefacción o refrigeración.

registrar_consumo()
Analiza el consumo energético promedio.

Impacto en rendimiento:
La separación en funciones permite actualizar algoritmos de control sin afectar el resto del sistema.

---

# Problema 2: Gestión de Inventario

Funciones:

registrar_entrada()
Añade productos al inventario.

registrar_salida()
Reduce el stock cuando se venden o utilizan productos.

calcular_nivel_optimo()
Calcula el inventario ideal basado en la demanda.

generar_alerta()
Detecta cuando el stock está por debajo del nivel óptimo.

Impacto en rendimiento:
La modularidad permite integrar fácilmente bases de datos o sistemas ERP.

---

# Problema 3: Sistema de Navegación para Vehículo Autónomo

Funciones:

leer_sensores_vehiculo()
Obtiene datos de proximidad y entorno.

calcular_ruta_optima()
Determina la mejor ruta hacia el destino.

detectar_obstaculo()
Analiza si existe peligro de colisión.

ajustar_velocidad()
Modifica la velocidad según el tráfico.

Impacto en rendimiento:
Las funciones separadas permiten paralelizar sensores, planificación y control del vehículo.

---

# Problema 4: Optimización de Producción

Funciones:

monitorear_maquinas()
Obtiene el estado operativo de las máquinas.

planificar_mantenimiento()
Programa mantenimiento preventivo.

analizar_rendimiento()
Calcula la eficiencia de producción.

ajustar_produccion()
Modifica la producción según la demanda.

Impacto en rendimiento:
La modularidad permite mejorar la eficiencia industrial reduciendo tiempos de parada.

---

# Problema 5: Sistema de Riego Automatizado

Funciones:

leer_humedad_suelo()
Obtiene datos de sensores de humedad.

consultar_clima()
Consulta previsiones meteorológicas.

calcular_riego_optimo()
Determina cuánta agua se necesita.

controlar_valvulas()
Activa o desactiva el riego en cada sección.

Impacto en rendimiento:
Reduce el consumo de agua y mejora la gestión agrícola mediante decisiones automatizadas.

---
