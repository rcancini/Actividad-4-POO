import os
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext


class LeerArchivo:
    def __init__(self, ruta_archivo: str = "prueba.txt"):
        self.ruta_archivo = ruta_archivo

    def leer_contenido(self) -> str:
        if not os.path.exists(self.ruta_archivo):
            raise FileNotFoundError(f"No se encontró el archivo: {self.ruta_archivo}")

        contenido_bytes = bytearray()
        with open(self.ruta_archivo, "rb") as flujo_bytes:
            byte_actual = flujo_bytes.read(1)
            while byte_actual:
                contenido_bytes.extend(byte_actual)
                byte_actual = flujo_bytes.read(1)

        return contenido_bytes.decode("utf-8", errors="replace")


class InterfazLeerArchivo:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Lectura de Archivo por Bytes - Ejercicio Pág. 418")
        self.root.geometry("500x400")
        self.root.resizable(False, False)

        tk.Label(
            root, text="Lector de Archivo (Flujo de Bytes)", font=("Arial", 14, "bold")
        ).pack(pady=10)

        frame_ruta = tk.Frame(root)
        frame_ruta.pack(padx=15, pady=5, fill="x")

        tk.Label(frame_ruta, text="Ruta:", font=("Arial", 10)).pack(side="left", padx=5)
        self.entry_ruta = tk.Entry(frame_ruta, width=42, font=("Arial", 10))
        self.entry_ruta.insert(0, os.path.abspath("prueba.txt"))
        self.entry_ruta.pack(side="left", padx=5)

        btn_examinar = tk.Button(
            frame_ruta, text="Buscar...", command=self.seleccionar_archivo, width=9
        )
        btn_examinar.pack(side="left", padx=3)

        frame_botones = tk.Frame(root)
        frame_botones.pack(pady=10)

        btn_leer = tk.Button(
            frame_botones,
            text="Leer Archivo",
            command=self.ejecutar_lectura,
            bg="#1565C0",
            fg="white",
            font=("Arial", 10, "bold"),
            width=16,
        )
        btn_leer.grid(row=0, column=0, padx=6)

        btn_limpiar = tk.Button(
            frame_botones,
            text="Limpiar Pantalla",
            command=self.limpiar_area,
            width=16,
        )
        btn_limpiar.grid(row=0, column=1, padx=6)

        tk.Label(
            root, text="Contenido del archivo:", font=("Arial", 10, "bold")
        ).pack(anchor="w", padx=18)

        self.txt_contenido = scrolledtext.ScrolledText(
            root, width=56, height=13, font=("Consolas", 10), state="disabled"
        )
        self.txt_contenido.pack(padx=15, pady=5)

    def seleccionar_archivo(self):
        ruta = filedialog.askopenfilename(
            title="Seleccionar archivo de texto",
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")],
        )
        if ruta:
            self.entry_ruta.delete(0, tk.END)
            self.entry_ruta.insert(0, ruta)

    def ejecutar_lectura(self):
        ruta = self.entry_ruta.get().strip()
        if not ruta:
            messagebox.showwarning("Ruta vacía", "Ingrese o seleccione la ruta de un archivo.")
            return

        try:
            lector = LeerArchivo(ruta)
            texto = lector.leer_contenido()
            self.txt_contenido.config(state="normal")
            self.txt_contenido.delete("1.0", tk.END)
            self.txt_contenido.insert(tk.END, texto)
            self.txt_contenido.config(state="disabled")
        except (FileNotFoundError, IOError) as e:
            messagebox.showerror("Error de lectura", str(e))

    def limpiar_area(self):
        self.txt_contenido.config(state="normal")
        self.txt_contenido.delete("1.0", tk.END)
        self.txt_contenido.config(state="disabled")


def main():
    ventana = tk.Tk()
    app = InterfazLeerArchivo(ventana)
    ventana.mainloop()


if __name__ == "__main__":
    main()