"""
En esta oportunidad vamos a practicar con los packages:
    - numpy
    - pandas
    - matplotlib

NOTA: Si ves una advertencia de que no se encuantran los paquetes `numpy`, `pandas`
o `matplotlib`, ejecuta:

    `uv sync`

NOTA: Los ejercicios de este archivo en adelante son generados por cursor, y están
abiertos a mejoras a través del mecanismo de PRs como todo lo anterior.
"""

# Importaciones necesarias
# from typing import Any
import os

import numpy as np
import pandas as pd
#import matplotlib
# matplotlib.use('agg') 
import matplotlib.pyplot as plt



# Ruta al dataset (relativa al directorio del archivo)
_current_dir = os.path.dirname(os.path.abspath(__file__))
DATASET_PATH = os.path.join(_current_dir, "exercises_5_data", "dataset.csv")

# -----------------------------------------------------------------------------
# EJERCICIOS DE NUMPY
# -----------------------------------------------------------------------------


def numpy_ejercicio_1(arr: np.ndarray) -> float:
    a= np.mean(arr)
    """
    Ejercicio 1: Calcula la media (promedio) de un array de numpy.

    Debe usar la función np.mean() para calcular el promedio de todos los elementos
    del array.

    Args:
        arr: Array de numpy con valores numéricos

    Returns:
        float: La media de todos los elementos del array
    """
    return a

arreg = np.array([[1,2,3],[4,5,6]])

numpy_ejercicio_1(arreg)
def numpy_ejercicio_2(arr: np.ndarray) -> np.ndarray:
    arreg_unidim = np.array([0,1,2,3,4,5,6,7,8,9])
    """
    Ejercicio 2: Crea un array de numpy con valores del 0 al 9 (inclusive).
    
    Debe usar np.arange() o np.array() para crear un array unidimensional
    con los valores [0, 1, 2, 3, 4, 5, 6, 7, 8, 9].

    Args:
        arr: Este parámetro no se usa, pero debe mantenerse por compatibilidad

    Returns:
        np.ndarray: Array con valores del 0 al 9
    """
    return arreg_unidim


def numpy_ejercicio_3(arr: np.ndarray) -> tuple[int, int]:
   # arreg= np.arange(1, 6, 1, dtype= float)
    #arreg = np.array([1,2,3,4,5])
    #arr_shape = arreg.shape

    #arr_tupshape = tuple(arr_shape)

    """
    Ejercicio 3: Obtiene la forma (shape) de un array de numpy.

    Debe usar el atributo .shape del array para obtener sus dimensiones.
    Retorna una tupla con (filas, columnas) o (dimensiones).

    Args:
        arr: Array de numpy

    Returns:
        tuple: Tupla con las dimensiones del array (filas, columnas)
    """
    return arr.shape


def numpy_ejercicio_4(arr: np.ndarray) -> np.ndarray:
    #filtro = arr > 5
    #arr_filtradonumpy = arr[filtro]
    """
    Ejercicio 4: Filtra un array para obtener solo los valores mayores a un umbral.

    Debe usar indexación booleana de numpy para filtrar los elementos.
    Por ejemplo, si el umbral es 5, debe retornar solo los valores > 5.

    Args:
        arr: Array de numpy con valores numéricos

    Returns:
        np.ndarray: Array filtrado con solo los valores mayores a 5
    """
    return arr[arr > 5]


def numpy_ejercicio_5(arr1: np.ndarray, arr2: np.ndarray) -> np.ndarray:
    suma = np.add(arr1,arr2)
    """
    Ejercicio 5: Suma elemento a elemento dos arrays de numpy.

    Debe usar la operación de suma de numpy (puede ser + o np.add())
    para sumar los arrays elemento por elemento.

    Args:
        arr1: Primer array de numpy
        arr2: Segundo array de numpy (misma forma que arr1)

    Returns:
        np.ndarray: Array resultante de la suma elemento a elemento
    """
    return suma


def numpy_ejercicio_6(arr: np.ndarray) -> np.ndarray:
    arr3x4=arr.reshape(3, 4)
    """
    Ejercicio 6: Reshape un array unidimensional a una matriz 2D.

    Debe usar np.reshape() para convertir un array 1D en una matriz 2D.
    Por ejemplo, un array de 12 elementos puede convertirse en una matriz 3x4.

    Args:
        arr: Array unidimensional de numpy

    Returns:
        np.ndarray: Array reshapeado a matriz 2D (3 filas x 4 columnas)
    """
    return arr3x4


def numpy_ejercicio_7(arr: np.ndarray) -> dict[str, float]:
    media = arr.mean()
    desvstand= arr.std()
    min = arr.min()
    max = arr.max()

    dicc= {"media" : media ,
           "desviacion" : desvstand ,
           "minimo" : min,
           "maximo" : max
           }
    
    """
    Ejercicio 7: Calcula múltiples estadísticas de un array.

    Debe calcular la media, desviación estándar, mínimo y máximo de un array
    usando las funciones np.mean(), np.std(), np.min() y np.max().
    Retorna un diccionario con las claves: 'media', 'desviacion', 'minimo', 'maximo'.

    Args:
        arr: Array de numpy con valores numéricos

    Returns:
        dict: Diccionario con las estadísticas calculadas
    """
    return dicc


# -----------------------------------------------------------------------------
# EJERCICIOS DE PANDAS
# -----------------------------------------------------------------------------


def pandas_ejercicio_1() -> pd.DataFrame:
    df = pd.read_csv('./exercises/exercises_5_data/dataset.csv')
    """
    Ejercicio 1: Carga el dataset CSV en un DataFrame de pandas.

    Debe usar pd.read_csv() para cargar el archivo ubicado en DATASET_PATH.
    Retorna el DataFrame completo.

    Returns:
        pd.DataFrame: DataFrame con los datos del CSV
    """
    return df


def pandas_ejercicio_2(df: pd.DataFrame) -> int:

    datframe1 = df.shape
    datframefilas = datframe1[0]
    """
    Ejercicio 2: Obtiene el número de filas y columnas del DataFrame.

    Debe usar el atributo .shape del DataFrame para obtener sus dimensiones.
    Retorna solo el número de filas (primer elemento de la tupla shape).

    Args:
        df: DataFrame de pandas

    Returns:
        int: Número de filas en el DataFrame
    """
    return datframefilas


def pandas_ejercicio_3(df: pd.DataFrame) -> pd.Series:
    dfcolumna = df['producto']
    """
    Ejercicio 3: Obtiene una columna específica del DataFrame.

    Debe usar la indexación de pandas (df['columna'] o df.columna) para
    obtener la columna 'producto' del DataFrame.

    Args:
        df: DataFrame de pandas

    Returns:
        pd.Series: Serie con los valores de la columna 'producto'
    """
    return dfcolumna


def pandas_ejercicio_4(df: pd.DataFrame) -> pd.DataFrame:
    mascara = df['cantidad'] > 5
    df_filtrado = df[mascara]

    """
    Ejercicio 4: Filtra el DataFrame para obtener solo filas que cumplan una condición.

    Debe usar indexación booleana (df[condicion]) para filtrar las filas donde
    la columna 'cantidad' sea mayor a 5.

    Args:
        df: DataFrame de pandas

    Returns:
        pd.DataFrame: DataFrame filtrado con solo las filas donde cantidad > 5
    """
    return df_filtrado


def pandas_ejercicio_5(df: pd.DataFrame) -> float:
    promedio = df['total'].mean()
    """
    Ejercicio 5: Calcula el promedio de una columna numérica.

    Debe usar el método .mean() de pandas sobre la columna 'total' del DataFrame.

    Args:
        df: DataFrame de pandas

    Returns:
        float: Promedio de los valores en la columna 'total'
    """
    return promedio


def pandas_ejercicio_6(df: pd.DataFrame) -> pd.DataFrame:
    dftotalcategoria = df.groupby(['categoria'])['total'].sum().reset_index()
    
    """
    Ejercicio 6: Agrupa datos y calcula estadísticas por grupo.

    Debe usar .groupby() para agrupar por la columna 'categoria' y luego
    calcular la suma de la columna 'total' para cada grupo usando .sum().

    Args:
        df: DataFrame de pandas

    Returns:
        pd.DataFrame: DataFrame con los resultados del groupby (categoria y suma de total)
    """
    return dftotalcategoria

#print(pandas_ejercicio_6(df))
def pandas_ejercicio_7(df: pd.DataFrame) -> pd.DataFrame:

    dfordenado = df.sort_values(['total'], ascending=False)
    """
    Ejercicio 7: Ordena el DataFrame por una columna en orden descendente.

    Debe usar .sort_values() para ordenar el DataFrame por la columna 'total'
    en orden descendente (ascending=False).

    Args:
        df: DataFrame de pandas

    Returns:
        pd.DataFrame: DataFrame ordenado por 'total' de mayor a menor
    """
    return dfordenado


# -----------------------------------------------------------------------------
# EJERCICIOS DE MATPLOTLIB
# -----------------------------------------------------------------------------


def matplotlib_ejercicio_1(x: list[float], y: list[float]) -> None:
    plt.plot(x , y)

    plt.xlabel(r'$x$', fontsize=18)
    plt.ylabel(r'$y$', fontsize=18)
    plt.title("$Lineal-x-y$", fontsize=16)
    plt.show()
    """
    Ejercicio 1: Crea un gráfico de línea básico.

    Debe usar plt.plot() para crear un gráfico de línea con los datos x e y,
    y luego plt.show() para mostrarlo.

    Args:
        x: Lista de valores para el eje X
        y: Lista de valores para el eje Y
    """
    


def matplotlib_ejercicio_2(x: list[float], y: list[float]) -> None:
    plt.plot(x , y , linewidth=4)

    plt.xlabel(r'$x$')
    plt.ylabel(r'$y$')
    plt.title("$Lineal-x-y$")
    plt.show()
   
    """
    Ejercicio 2: Crea un gráfico de línea con título y etiquetas de ejes.

    Debe usar plt.plot() para el gráfico, plt.title() para el título,
    plt.xlabel() y plt.ylabel() para las etiquetas de los ejes,
    y plt.show() para mostrarlo.

    Args:
        x: Lista de valores para el eje X
        y: Lista de valores para el eje Y
    """
    


def matplotlib_ejercicio_3(values: list[float], labels: list[str]) -> None:

    plt.bar(labels, values)
    plt.show()
    """
    Ejercicio 3: Crea un gráfico de barras.

    Debe usar plt.bar() para crear un gráfico de barras con los valores y etiquetas
    proporcionados, y plt.show() para mostrarlo.

    Args:
        values: Lista de valores para las barras
        labels: Lista de etiquetas para cada barra
    """
    


def matplotlib_ejercicio_4(values: list[float]) -> None:
    plt.hist(values)
    plt.show()
    """
    Ejercicio 4: Crea un histograma.

    Debe usar plt.hist() para crear un histograma de los valores proporcionados,
    y plt.show() para mostrarlo.

    Args:
        values: Lista de valores para el histograma
    """
    


def matplotlib_ejercicio_5(x: list[float], y1: list[float], y2: list[float]) -> None:
    plt.plot(x,y1)
    plt.plot(x,y2)
    plt.legend("grafico bilineal")
    plt.show()
    """
    Ejercicio 5: Crea un gráfico con múltiples líneas.

    Debe usar plt.plot() dos veces para crear dos líneas en el mismo gráfico,
    usar plt.legend() para agregar una leyenda, y plt.show() para mostrarlo.

    Args:
        x: Lista de valores para el eje X
        y1: Lista de valores para la primera línea
        y2: Lista de valores para la segunda línea
    """
    


def matplotlib_ejercicio_6(df: pd.DataFrame) -> None:
    dftotalcategoria = df.groupby(['categoria'])['total'].sum().reset_index()
    plt.bar(dftotalcategoria['categoria'], dftotalcategoria['total'])
    plt.title('$total agrupado por categoria$')
    plt.xlabel(r'$categorias$')
    plt.ylabel(r'$totales$')
    plt.show()

    """
    Ejercicio 6: Crea un gráfico de barras desde un DataFrame de pandas.

    Debe agrupar el DataFrame por 'categoria' y sumar 'total', luego usar
    plt.bar() para crear el gráfico con las categorías en el eje X y los totales
    en el eje Y. Agregar título y etiquetas de ejes.

    Args:
        df: DataFrame de pandas con columnas 'categoria' y 'total'
    """
    


def matplotlib_ejercicio_7(df: pd.DataFrame) -> None:
    # Método directo de Pandas (automático)
    plt.figure(figsize=(10, 6))
    scatter = df.plot.scatter(x='cantidad', 
                         y='total', 
                         
                         colormap='Set1',
                         s=df['cantidad']*15,
                         alpha=0.8,
                         edgecolors='black')

    plt.title("Cantidad vs Total" , fontsize=16, fontweight='bold')
    plt.xlabel("Cantidad", fontsize=12, fontweight='bold')
    plt.ylabel("Total", fontsize=12, fontweight='bold')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()

    """
    Ejercicio 7: Crea un gráfico de dispersión (scatter plot) con personalización.

    Debe usar plt.scatter() para crear un gráfico de dispersión con 'cantidad' en el eje X
    y 'total' en el eje Y. Agregar título, etiquetas de ejes, y usar plt.show().

    Args:
        df: DataFrame de pandas con columnas 'cantidad' y 'total'
    """
    
