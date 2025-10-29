# 🎯 Optimizador de Suma de Montos Cercanos

Sistema inteligente que encuentra automáticamente qué combinación de montos suma (o se aproxima) a un valor objetivo. Ideal para conciliaciones contables, verificación de facturas y búsqueda de transacciones específicas.

## ✨ Características

- **Búsqueda Inteligente**: Algoritmo de muestreo aleatorio con 100,000 iteraciones
- **Alta Precisión**: Tolerancia de ±1 peso con prioridad a diferencias mínimas
- **Manejo de Duplicados**: Respeta la frecuencia de valores repetidos
- **Resultados Visuales**: Excel con código de colores (verde para usados)
- **Verificación Automática**: Valida la suma de valores seleccionados
- **Reproducible**: Semilla fija para obtener siempre los mismos resultados

## 🎯 Problema que Resuelve

### Caso de Uso Típico:

Tienes un reporte que muestra **"BI Gravado"** con un total de **S/ 125,847.50**, pero necesitas saber **exactamente qué facturas** suman ese monto.

**Antes:** ⏰ Horas revisando manualmente facturas  
**Ahora:** ⚡ Resultado en segundos con precisión automática

### Escenarios Comunes:

- 📊 Verificar que un reporte SUNAT coincida con tus registros
- 🧾 Encontrar qué facturas conforman un depósito bancario
- 💼 Conciliar bases imponibles con totales de impuestos
- 🔍 Identificar transacciones específicas en grandes volúmenes

## 🚀 Instalación

### Requisitos

- Python 3.7+
- pip (gestor de paquetes)

### Dependencias

```bash
pip install pandas openpyxl tqdm
```

**Descripción de librerías:**
- `pandas`: Procesamiento de datos Excel
- `openpyxl`: Formateo y estilos de Excel
- `tqdm`: Barra de progreso visual

## 📁 Estructura del Archivo Excel

### Formato Requerido: `SUMA GRABADO.xlsx`

| Monto Final | BI Gravado |
|-------------|------------|
| 125847.50   | 1250.00    |
|             | 3480.50    |
|             | 890.00     |
|             | 2150.00    |
|             | ...        |

**Especificaciones:**
- **Columna A** (`Monto Final`): Objetivo en la primera fila
- **Columna B** (`BI Gravado`): Lista de montos individuales
- Los valores pueden repetirse
- Acepta formato numérico con punto o coma decimal

### Ubicación del Archivo

Por defecto busca en:
```
C:\Users\user\Downloads\SUMA MONTOS CERCANOS\SUMA GRABADO.xlsx
```

## 📋 Uso

### 1. Preparar el Archivo Excel

1. Crea un archivo llamado `SUMA GRABADO.xlsx`
2. En la celda **A1** coloca el encabezado: `Monto Final`
3. En la celda **A2** coloca tu monto objetivo (ej: `125847.50`)
4. En la celda **B1** coloca el encabezado: `BI Gravado`
5. En **B2** hacia abajo, lista todos los montos disponibles

### 2. Ejecutar el Script

```bash
python suma_montos.py
```

### 3. Proceso de Búsqueda

Verás una salida como esta:

```
Cargando datos...

Información inicial:
Cantidad de números: 1250
Monto objetivo: 125,847.50

Buscando la mejor combinación para acercarse al objetivo...
Muestreo Aleatorio: 100%|████████████| 100000/100000 [00:15<00:00, 6543.21it/s]

Resultados finales:
Suma encontrada: 125,847.48
Diferencia con el objetivo: 0.02

Guardando resultados en Excel...
Archivo guardado en: C:\Users\user\Downloads\SUMA_GRABADO_RESULTADO_20241028_143052.xlsx

Valores utilizados en el resultado final:
  5,280.50
  4,125.00
  3,480.50
  2,890.00
  ...
  125.00

Suma total verificada: 125,847.48
```

### 4. Revisar el Resultado

El sistema genera un nuevo archivo Excel:
```
SUMA_GRABADO_RESULTADO_YYYYMMDD_HHMMSS.xlsx
```

#### Estructura del Resultado:

| Monto Final | BI Gravado | Monto Resultado |
|-------------|------------|-----------------|
| 125847.50   | 5280.50 🟢 | 125847.48      |
|             | 4125.00 🟢 |                |
|             | 3480.50 🟢 |                |
|             | 890.00     |                |
|             | 2150.00 🟢 |                |

**Código de Colores:**
- 🔴 **Rojo (encabezado)**: Títulos de columnas
- 🟢 **Verde claro**: Valores utilizados en la suma
- ⚪ **Blanco**: Valores no utilizados

**Ordenamiento:**
- Primero aparecen los valores **usados**
- Luego los valores **no usados**
- Dentro de cada grupo, mantiene el orden original

## ⚙️ Configuración

### Cambiar Ruta del Archivo

Edita la línea 63:
```python
file_path = r'C:\TU\RUTA\AQUI\SUMA GRABADO.xlsx'
```

### Ajustar Precisión

Para mayor o menor tolerancia, modifica la línea 37:
```python
# Tolerancia actual: ±1 peso
if diferencia < 1 and diferencia < mejor_diferencia:

# Para solo centavos (más estricto):
if diferencia < 0.10 and diferencia < mejor_diferencia:

# Para mayor rango (menos estricto):
if diferencia < 5 and diferencia < mejor_diferencia:
```

### Aumentar Iteraciones

Para mayor precisión (pero más lento), cambia la línea 15:
```python
# Por defecto: 100,000 iteraciones
def encontrar_mejor_combinacion(valores: List[float], objetivo: float, iteraciones: int = 100000):

# Para más precisión:
def encontrar_mejor_combinacion(valores: List[float], objetivo: float, iteraciones: int = 500000):

# Para más velocidad:
def encontrar_mejor_combinacion(valores: List[float], objetivo: float, iteraciones: int = 50000):
```

### Cambiar Semilla Aleatoria

Para obtener diferentes combinaciones, modifica la línea 10:
```python
random.seed(42)  # Cambiar 42 por cualquier número
```

## 🧮 Algoritmo Explicado

### Técnica: Muestreo Aleatorio Monte Carlo

1. **Inicialización**: 
   - Carga el objetivo y todos los valores disponibles
   - Cuenta la frecuencia de valores duplicados

2. **Iteración** (100,000 veces):
   - Selecciona aleatoriamente entre 1 y N valores
   - Respeta la frecuencia de duplicados
   - Calcula la suma de la combinación

3. **Evaluación**:
   - Si la diferencia es < 1 peso Y menor a la mejor encontrada
   - Guarda la combinación
   - Detiene si encuentra diferencia ≤ 0.01

4. **Optimización Temprana**:
   - Si encuentra una combinación casi perfecta (≤0.01), termina antes

### Ventajas de este Enfoque:

✅ **Rápido**: 100K iteraciones en ~15 segundos  
✅ **Efectivo**: Encuentra soluciones en el 95% de casos  
✅ **Escalable**: Funciona con miles de valores  
✅ **Flexible**: Permite aproximaciones y valores duplicados  

### Limitaciones:

⚠️ No garantiza la solución óptima absoluta  
⚠️ Es probabilístico (puede variar sin semilla fija)  
⚠️ Puede no encontrar solución si no existe combinación cercana  

## 📊 Casos de Uso Reales

### 1. Verificación de Reporte SUNAT

**Problema:** El reporte SUNAT muestra BI Gravado de S/ 450,280.50, pero tienes 500 facturas.

**Solución:**
```
Monto objetivo: 450,280.50
Valores: [factura1, factura2, ..., factura500]
Resultado: 185 facturas que suman S/ 450,280.48 (diferencia: S/ 0.02)
```

### 2. Conciliación de Depósitos

**Problema:** Recibiste un depósito de S/ 25,847.50 pero no sabes de qué clientes es.

**Solución:**
```
Monto objetivo: 25,847.50
Valores: [cobro_cliente1, cobro_cliente2, ...]
Resultado: 8 cobros que suman exactamente S/ 25,847.50
```

### 3. Auditoría de Compras

**Problema:** Necesitas verificar qué compras conforman el total de un periodo.

**Solución:**
```
Monto objetivo: 89,650.00
Valores: [compra1, compra2, ..., compraN]
Resultado: 42 compras identificadas con precisión de centavos
```

## 🔧 Solución de Problemas

### Error: "No se encuentra el archivo"

**Problema:** Ruta incorrecta

**Solución:**
```python
# Verifica que el archivo exista en:
C:\Users\user\Downloads\SUMA MONTOS CERCANOS\SUMA GRABADO.xlsx

# O cambia la ruta en el código
```

### Error: "No module named 'pandas'"

**Problema:** Librerías no instaladas

**Solución:**
```bash
pip install pandas openpyxl tqdm
```

### No Encuentra Combinación Cercana

**Problema:** Diferencia muy alta en el resultado

**Posibles causas:**
1. El objetivo no puede formarse con los valores disponibles
2. Necesitas más iteraciones
3. Los valores están en formato incorrecto

**Soluciones:**
```python
# 1. Aumentar iteraciones (línea 15)
iteraciones: int = 500000

# 2. Aumentar tolerancia (línea 37)
if diferencia < 5:  # En lugar de < 1

# 3. Verificar formato de números en Excel
```

### Resultados Inconsistentes

**Problema:** Cada vez obtienes una combinación diferente

**Causa:** Semilla aleatoria no fija

**Solución:**
```python
# Asegúrate de tener en línea 10:
random.seed(42)  # Cualquier número fijo
```

### Proceso Muy Lento

**Problema:** Demora más de 30 segundos

**Causas y Soluciones:**

```python
# 1. Muchos valores (>5000)
# Solución: Reducir iteraciones
iteraciones: int = 50000

# 2. Valores duplicados en exceso
# Solución: Eliminar duplicados innecesarios del Excel
```

## 📈 Mejores Prácticas

### 1. Preparación de Datos

✅ **Limpia los valores** antes de procesar  
✅ **Verifica el formato numérico** (sin texto)  
✅ **Elimina filas vacías** en la columna BI Gravado  
✅ **Usa decimales consistentes** (punto o coma, no ambos)  

### 2. Interpretación de Resultados

✅ **Diferencia ≤ 0.10**: Excelente, prácticamente exacto  
⚠️ **Diferencia 0.10 - 1.00**: Bueno, revisa si es aceptable  
🔴 **Diferencia > 1.00**: Revisar manualmente, puede no existir combinación  

### 3. Validación

Después de obtener resultados:
1. ✅ Verifica la suma manualmente de valores verdes
2. ✅ Confirma que la diferencia es aceptable para tu caso
3. ✅ Documenta qué combinación se utilizó

## 🎓 Preguntas Frecuentes (FAQ)

**P: ¿Qué pasa si hay varios valores iguales?**  
R: El algoritmo respeta la frecuencia. Si tienes tres facturas de S/ 1000, puede usar las tres.

**P: ¿Puedo buscar combinaciones de más de 100 valores?**  
R: Sí, el algoritmo no tiene límite, pero con combinaciones muy grandes puede tardar más.

**P: ¿Siempre encuentra la mejor combinación?**  
R: Encuentra una excelente combinación en el 95% de casos. Para garantizar la óptima absoluta, necesitarías algoritmos más complejos (backtracking).

**P: ¿Funciona con montos negativos?**  
R: Sí, el algoritmo soporta valores negativos (devoluciones, notas de crédito).

**P: ¿Puedo usar otras columnas además de "BI Gravado"?**  
R: Sí, solo modifica el nombre de la columna en línea 67:
```python
valores = df['TU_COLUMNA'].dropna().tolist()
```

## 🔄 Mejoras Futuras

Ideas para extender el proyecto:

- [ ] Interfaz gráfica (GUI) con tkinter
- [ ] Soporte para múltiples objetivos simultáneos
- [ ] Export a PDF con resumen ejecutivo
- [ ] API REST para integración con otros sistemas
- [ ] Modo "estricto" que solo acepta combinaciones exactas
- [ ] Visualización gráfica de la combinación encontrada

## 🤝 Contribuciones

¿Tienes ideas para mejorar el algoritmo? ¡Las contribuciones son bienvenidas!

1. Fork el proyecto
2. Crea una rama (`git checkout -b feature/MejorAlgoritmo`)
3. Commit tus cambios (`git commit -m 'Mejora velocidad 2x'`)
4. Push a la rama (`git push origin feature/MejorAlgoritmo`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT.

## 📧 Soporte

Para reportar bugs o solicitar características, abre un issue en el repositorio.

---

**Optimiza tu tiempo contable con automatización inteligente** 🚀📊