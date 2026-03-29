import tkinter as tk
from tkinter import ttk
from servicios.tarea_servicio import TareaServicio

class AppTkinter:
    def __init__(self, root):
        self.root = root
        self.root.title("Lista de Tareas")

        self.servicio = TareaServicio()

        self.crear_widgets()
        self.configurar_eventos()

    def crear_widgets(self):
        # Entrada
        self.entry = tk.Entry(self.root, width=40)
        self.entry.pack(pady=10)

        # Botones
        frame_botones = tk.Frame(self.root)
        frame_botones.pack()

        self.btn_agregar = tk.Button(frame_botones, text="Añadir Tarea", command=self.agregar_tarea)
        self.btn_agregar.grid(row=0, column=0, padx=5)

        self.btn_completar = tk.Button(frame_botones, text="Marcar Completada", command=self.completar_tarea)
        self.btn_completar.grid(row=0, column=1, padx=5)

        self.btn_eliminar = tk.Button(frame_botones, text="Eliminar", command=self.eliminar_tarea)
        self.btn_eliminar.grid(row=0, column=2, padx=5)

        # Lista de tareas
        self.lista = tk.Listbox(self.root, width=50, height=10)
        self.lista.pack(pady=10)

    def configurar_eventos(self):
        # Evento teclado: ENTER
        self.entry.bind("<Return>", lambda event: self.agregar_tarea())

        # Evento ratón: doble clic
        self.lista.bind("<Double-1>", lambda event: self.completar_tarea())

    def agregar_tarea(self):
        descripcion = self.entry.get()
        tarea = self.servicio.agregar_tarea(descripcion)

        if tarea:
            self.lista.insert(tk.END, f"{tarea.id}. {tarea.descripcion}")
            self.entry.delete(0, tk.END)

    def obtener_id_seleccionado(self):
        seleccion = self.lista.curselection()
        if not seleccion:
            return None

        texto = self.lista.get(seleccion[0])
        id_tarea = int(texto.split(".")[0])
        return id_tarea, seleccion[0]

    def completar_tarea(self):
        resultado = self.obtener_id_seleccionado()
        if not resultado:
            return

        id_tarea, index = resultado
        tarea = self.servicio.completar_tarea(id_tarea)

        if tarea:
            self.lista.delete(index)
            self.lista.insert(index, f"{tarea.id}. [Hecho] {tarea.descripcion}")
            self.lista.itemconfig(index, {'fg': 'gray'})

    def eliminar_tarea(self):
        resultado = self.obtener_id_seleccionado()
        if not resultado:
            return

        id_tarea, index = resultado
        self.servicio.eliminar_tarea(id_tarea)
        self.lista.delete(index)