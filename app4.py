import tkinter as tk 

def mostrardatos():
    txtnombre.delete(0, tk.END)
    txtapellido.delete(0, tk.END)
    txtemail.delete(0, tk.END)
    txttelefono.delete(0, tk.END)


ventana = tk.Tk()

# Configuracion de la ventana
ancho = ventana.winfo_screenmmwidth()
alto = ventana.winfo_screenheight()

ventana.geometry(f"{ancho}x{alto}")

ventana.title("App con Place")
ventana.resizable(False,False)

# Definicion de etiquetas y campos de entrada
inicio = tk.Label(ventana, text="Formulario de registro", font=("Arial", 24))
lblnombre = tk.Label(ventana, text="Nombre")
lblapellido = tk.Label(ventana, text="Apellido")
lblemail = tk.Label(ventana, text="Email")
lbltelefono = tk.Label(ventana, text="Telefono")

# Ubicacion de etiqetas usando place
inicio.place(x=100, y=20)
lblnombre.place(x=100, y=80)
lblapellido.place(x=100, y=120)
lblemail.place(x=100, y=160)
lbltelefono.place(x=100, y=200)

# Definicion de campos de entrada
txtnombre = tk.Entry(ventana, width=30)
txtapellido = tk.Entry(ventana, width=30)
txtemail = tk.Entry(ventana, width=30)
txttelefono = tk.Entry(ventana, width=30)

# Ubicacion de campos de entrada usando place
txtnombre.place(x=250, y=80)
txtapellido.place(x=250, y=120)
txtemail.place(x=250, y=160)
txttelefono.place(x=250, y=200)

# Boton 
btnGuardar = tk.Button(ventana, text="Guardar", command=mostrardatos) 
btnGuardar.place(x=200, y=250)

# Panel de informacion
info= tk.Label(ventana, text="", fg="black")
info.place(x=150, y=300)

ventana.mainloop()
