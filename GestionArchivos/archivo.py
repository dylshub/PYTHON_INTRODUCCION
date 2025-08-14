#CRUD CON ARCHIVOS TXT EN PYTHON
#Utilizamos la funcion open() para abrir 
# o crear un archivo

#Para guardar (escribir) datos, utilizamos 
#el modo 'w' o 'a'

#'w' sirve para sobreescribir
#'a' sirve para agregar (append)

#usamos .write() o .writelines() para 
#guardar texto 


#EJEMPLO

#abrir y si no existe crea el archivo 
# utilizando el modo 'w'(sobreescribir)

archivo = open("Sexto.txt", "w")

#escribir texto 
archivo.write("BIENVENIDOS")

#Cerrar el archivo
archivo.close()