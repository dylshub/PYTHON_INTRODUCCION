import sqlite3
import tkinter as tk
from tkinter import messagebox

# =========================
# FUNCIONES DE BASE DE DATOS
# =========================

def conectar():
    conexion = sqlite3.connect("usuarios.db")
    cursor = conexion.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            correo TEXT NOT NULL
        )
    """)
    conexion.commit()
    conexion.close()

def agregar_usuario():
    nombre = entrada_nombre.get()
    correo = entrada_correo.get()

    if nombre == "" or correo == "":
        messagebox.showwarning("Campos vacíos", "Por favor, completa todos los campos.")
        return

    conexion = sqlite3.connect("usuarios.db")
    cursor = conexion.cursor()
    cursor.execute("INSERT INTO usuarios (nombre, correo) VALUES (?, ?)", (nombre, correo))
    conexion.commit()
    conexion.close()
    entrada_nombre.delete(0, tk.END)
    entrada_correo.delete(0, tk.END)
    mostrar_usuarios()

def mostrar_usuarios():
    lista_usuarios.delete(0, tk.END)
    conexion = sqlite3.connect("usuarios.db")
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM usuarios")
    for fila in cursor.fetchall():
        lista_usuarios.insert(tk.END, f"{fila[0]} - {fila[1]} - {fila[2]}")
    conexion.close()

def seleccionar_usuario(event):
    global usuario_seleccionado
    try:
        indice = lista_usuarios.curselection()[0]
        texto = lista_usuarios.get(indice)
        partes = texto.split(" - ")
        usuario_seleccionado = int(partes[0])
        entrada_nombre.delete(0, tk.END)
        entrada_nombre.insert(0, partes[1])
        entrada_correo.delete(0, tk.END)
        entrada_correo.insert(0, partes[2])
    except IndexError:
        pass

def actualizar_usuario():
    try:
        nombre = entrada_nombre.get()
        correo = entrada_correo.get()
        conexion = sqlite3.connect("usuarios.db")
        cursor = conexion.cursor()
        cursor.execute("UPDATE usuarios SET nombre = ?, correo = ? WHERE id = ?", (nombre, correo, usuario_seleccionado))
        conexion.commit()
        conexion.close()
        mostrar_usuarios()
        entrada_nombre.delete(0, tk.END)
        entrada_correo.delete(0, tk.END)
    except:
        messagebox.showerror("Error", "Selecciona un usuario primero")

def eliminar_usuario():
    try:
        conexion = sqlite3.connect("usuarios.db")
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM usuarios WHERE id = ?", (usuario_seleccionado,))
        conexion.commit()
        conexion.close()
        mostrar_usuarios()
        entrada_nombre.delete(0, tk.END)
        entrada_correo.delete(0, tk.END)
    except:
        messagebox.showerror("Error", "Selecciona un usuario primero")

# =========================
# INTERFAZ GRÁFICA
# =========================

conectar()
ventana = tk.Tk()
ventana.title("CRUD de Usuarios con SQLite y Tkinter")
ventana.geometry("500x400")

tk.Label(ventana, text="Nombre:").pack()
entrada_nombre = tk.Entry(ventana)
entrada_nombre.pack()

tk.Label(ventana, text="Correo:").pack()
entrada_correo = tk.Entry(ventana)
entrada_correo.pack()

tk.Button(ventana, text="Agregar", command=agregar_usuario, bg="green", fg="white").pack(pady=5)
tk.Button(ventana, text="Actualizar", command=actualizar_usuario, bg="blue", fg="white").pack(pady=5)
tk.Button(ventana, text="Eliminar", command=eliminar_usuario, bg="red", fg="white").pack(pady=5)

lista_usuarios = tk.Listbox(ventana, width=60)
lista_usuarios.pack(pady=10)
lista_usuarios.bind("<<ListboxSelect>>", seleccionar_usuario)

mostrar_usuarios()

ventana.mainloop()
