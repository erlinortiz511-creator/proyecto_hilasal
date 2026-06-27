def back(nombre, telefono, correo, tabla):
    n = nombre.get()
    t = telefono.get()
    c = correo.get()

    tabla.insert("", "end", values=(n, t, c))

    nombre.delete(0, "end")
    telefono.delete(0, "end")
    correo.delete(0, "end")