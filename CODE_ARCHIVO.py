import tkinter as tk

class Interfaz:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Lector de archivos")
        self.ventana.resizable(False, False)

        # Título
        self.titulo = tk.Label(self.ventana, text="Contenido del archivo de texto", font=("Arial", 14, "bold"))
        self.titulo.pack(pady=10)

        # Cuadro de texto
        self.texto = tk.Text(self.ventana, width=60, height=20, bg="white", fg="black", font=("Consolas", 11))
        self.texto.pack(padx=10, pady=10)

        # Frame de botones principales
        self.frame_botones = tk.Frame(self.ventana)
        self.frame_botones.pack(pady=10)

        # Botones principales
        self.btn_visualizar = tk.Button(self.frame_botones, text="Visualizar", command=self.visualizar, width=15)
        self.btn_visualizar.grid(row=0, column=0, padx=10)

        self.btn_limpiar = tk.Button(self.frame_botones, text="Limpiar", command=self.limpiar, width=15)
        self.btn_limpiar.grid(row=0, column=1, padx=10)

        # Botón lector y etiqueta
        self.btn_lector = tk.Button(self.ventana, text="Lector", width=20)
        self.btn_lector.pack(pady=5)

        self.lbl_lector = tk.Label(self.ventana, text="", font=("Arial", 11))

    def visualizar(self):
        archivo = "C:\\Users\\osman\\OneDrive\\Escritorio\\POO_ARCHIVO\\Texto.txt"
        try:
            with open(archivo, "r", encoding="utf-8") as Texto:
                contenido_txt = Texto.read()
                self.texto.delete("1.0", tk.END)
                self.texto.insert(tk.END, contenido_txt)

                # Si el archivo está vacío
                if not contenido_txt.strip():
                    self.btn_lector.pack_forget()
                    self.lbl_lector.config(text="El archivo está vacío")
                    self.lbl_lector.pack(pady=5)

        except (FileNotFoundError, IOError):
            self.texto.delete("1.0", tk.END)
            self.texto.insert(tk.END, "No se pudo leer el archivo de texto")
            self.btn_lector.pack_forget()
            self.lbl_lector.config(text="No se pudo leer el archivo de texto")
            self.lbl_lector.pack(pady=5)

    def limpiar(self):
        self.texto.delete("1.0", tk.END)
        self.lbl_lector.pack_forget()
        self.btn_lector.pack(pady=5)


class Programa:
    def __init__(self):
        self.ventana = tk.Tk()
        self.interfaz = Interfaz(self.ventana)

    def ejecutar(self):
        self.ventana.mainloop()


# Ejecutar el programa
if __name__ == "__main__":
    Programa = Programa()
    Programa.ejecutar()
