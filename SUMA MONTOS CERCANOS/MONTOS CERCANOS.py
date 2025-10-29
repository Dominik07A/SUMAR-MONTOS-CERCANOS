import pandas as pd
import openpyxl
from openpyxl.styles import PatternFill, Font
import random
from typing import List, Tuple
from tqdm import tqdm
from collections import Counter
from datetime import datetime

# Fijar la semilla para obtener resultados reproducibles
random.seed(42)

def encontrar_mejor_combinacion(valores: List[float], objetivo: float, iteraciones: int = 100000) -> Tuple[list, float]:
    """
    Encuentra una combinación de valores cercana al objetivo mediante muestreo aleatorio,
    respetando la frecuencia de valores duplicados y permitiendo diferencias de centavos
    tanto por arriba como por abajo del objetivo.
    """
    mejor_combinacion = []
    mejor_suma = 0
    mejor_diferencia = float('inf')
    
    # Crear un diccionario con la frecuencia de cada valor
    frecuencia_original = Counter(valores)
    
    for _ in tqdm(range(iteraciones), desc="Muestreo Aleatorio"):
        # Crear una lista temporal de valores respetando las frecuencias
        valores_temp = []
        for valor, freq in frecuencia_original.items():
            valores_temp.extend([valor] * freq)
        
        # Realizar el muestreo aleatorio
        k = random.randint(1, len(valores_temp))
        combinacion = random.sample(valores_temp, k)
        suma = sum(combinacion)
        diferencia = abs(objetivo - suma)
        
        # Considerar la combinación si la diferencia es menor a 1 (solo centavos)
        # independientemente de si está por arriba o por abajo del objetivo
        if diferencia < 1 and diferencia < mejor_diferencia:
            mejor_diferencia = diferencia
            mejor_suma = suma
            mejor_combinacion = combinacion
            
        # Romper si la diferencia es <= 0.01 para precisión decimal
        if mejor_diferencia <= 0.01:
            break
    
    return sorted(mejor_combinacion, reverse=True), mejor_suma

def main():
    # Cargar el archivo Excel
    print("Cargando datos...", flush=True)
    file_path = r'C:\Users\user\Downloads\SUMA MONTOS CERCANOS\SUMA GRABADO.xlsx'
    df = pd.read_excel(file_path)
    
    # Obtener el monto objetivo y los valores
    monto_objetivo = df.iloc[0]['Monto Final']
    valores = df['BI Gravado'].dropna().tolist()
    
    print(f"\nInformación inicial:")
    print(f"Cantidad de números: {len(valores)}")
    print(f"Monto objetivo: {monto_objetivo:,.2f}")
    
    print("\nBuscando la mejor combinación para acercarse al objetivo...")
    # Encontrar la mejor combinación que se aproxime al monto objetivo
    valores_resultado, suma_resultado = encontrar_mejor_combinacion(valores, monto_objetivo)
    
    print(f"\nResultados finales:")
    print(f"Suma encontrada: {suma_resultado:,.2f}")
    print(f"Diferencia con el objetivo: {abs(monto_objetivo - suma_resultado):,.2f}")
    
    # Preparar el DataFrame para el resultado
    df['Monto Resultado'] = ''
    df.at[0, 'Monto Resultado'] = suma_resultado
    
    # Crear un contador para los valores usados
    valores_usados_contador = Counter(valores_resultado)
    
    # Crear nuevo DataFrame con los valores ordenados
    filas_usadas = []
    filas_no_usadas = []
    valores_contados = Counter()
    
    for idx, row in df.iterrows():
        valor = row['BI Gravado']
        if pd.notna(valor) and valor in valores_usados_contador and valores_contados[valor] < valores_usados_contador[valor]:
            filas_usadas.append(row)
            valores_contados[valor] += 1
        else:
            filas_no_usadas.append(row)
    
    # Concatenar los valores usados primero y luego los no usados
    df_ordenado = pd.concat([
        pd.DataFrame(filas_usadas),
        pd.DataFrame(filas_no_usadas)
    ]).reset_index(drop=True)
    
    print("\nGuardando resultados en Excel...")
    # Guardar en un nuevo archivo Excel con timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file_path = rf'C:\Users\user\Downloads\SUMA_GRABADO_RESULTADO_{timestamp}.xlsx'
    df_ordenado.to_excel(output_file_path, index=False)
    
    # Aplicar formato con openpyxl
    wb = openpyxl.load_workbook(output_file_path)
    ws = wb.active
    
    # Definir los estilos
    fill_green = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
    fill_red = PatternFill(start_color="FF0000", end_color="FF0000", fill_type="solid")
    font_white = Font(color="FFFFFF")
    
    # Aplicar formato a los encabezados
    for cell in ws[1]:
        cell.fill = fill_red
        cell.font = font_white
    
    # Aplicar el color verde a las filas utilizadas
    valores_marcados = Counter()
    
    # Identificar las filas que contienen los valores utilizados
    for row in ws.iter_rows(min_row=2, max_row=len(df_ordenado) + 1):
        valor = None
        for cell in row:
            if ws.cell(1, cell.column).value == 'BI Gravado':
                valor = cell.value
                break
                
        if valor in valores_usados_contador and valores_marcados[valor] < valores_usados_contador[valor]:
            for cell in row:
                cell.fill = fill_green
            valores_marcados[valor] += 1
    
    # Ajustar el ancho de las columnas al contenido
    for column in ws.columns:
        max_length = max(len(str(cell.value or "")) for cell in column)
        ws.column_dimensions[column[0].column_letter].width = max_length + 2
    
    # Guardar el archivo con el formato aplicado
    wb.save(output_file_path)
    
    print(f"\nArchivo guardado en: {output_file_path}")
    print("\nValores utilizados en el resultado final:")
    sum_check = 0
    for valor in valores_resultado:
        print(f"  {valor:,.2f}")
        sum_check += valor
    print(f"\nSuma total verificada: {sum_check:,.2f}")

if __name__ == "__main__":
    main()