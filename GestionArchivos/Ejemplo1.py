import os  #Permite manejar carpetas
import shutil #Para mover archivos 

archivos = os.listdir()  #Lista los archivos

for archivo in archivos: 
    if archivo.endswith(".txt"):
        shutil.move(archivo, "Documentos" )
    elif archivo.endswith(".png") or archivo.endswith(".jpg"):
        shutil.move(archivo,"Imagenes")
    elif archivo.endswith (".pdf"):
        shutil.move(archivo, "Otros")
    else:
        print("El archivo ", archivo, " No fue movido")
        