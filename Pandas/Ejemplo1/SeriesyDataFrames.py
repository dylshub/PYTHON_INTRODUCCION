import pandas as pd 
#serie
serie = pd.Series([10, 20, 30, 40])
print(serie)

#dataFrame
datos={
    'Nombre':['Dylan', 'Pedro', 'Luis'],
    'Edad': [14, 15, 16],
    'Grado': ['4to', '5to', '6to'],
    'Nota1':[100, 55, 32]
}

df = pd.DataFrame(datos)
print(df)

#ACCEDER A LOS DATOS 
print("ACCEDER A LOS DATOS")
print(df.head()) #muestra solo los primeros 5 datos

#ACCEDER A COLUMNA 
print(df['Nombre']) #muestra solo la columna nombre

#Filtro de datos 
print("Notas mayores a 60")
print(df[df['Nota1'] > 60])

#AGREGAR COLUMNA
df['Nota2'] = [10, 90, 100]

#CALCULAR PROMEDIO 
df['Promedio'] =(df['Nota1']+ df['Nota2'])/2

#IMPRIMIR DF CON LAS COLUMNAS AGREGADAS
print("..................")
print(df)

#ordenar y guardar datos
print("DataFrame Ordenado")
df_ordenado = df.sort_values(by='Promedio', ascending=False)
print(df_ordenado)

#GUARDAR EN UN ARCHIVO CSV

df.to_csv('estudiantes', index=False )