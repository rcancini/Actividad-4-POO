import os
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext


class EscribirArchivo:
    def __init__(self, ruta_archivo: str = "prueba.txt"):
        self.ruta_archivo = ruta_archivo

    def escribir_lineas(self, cantidad_lineas: int) -> str:
        if cantidad_lineas <= 0:
            raise ValueError("La cantidad de líneas debe ser mayor que cero.")

        contenido_generado = []
        with open(self.ruta_archivo, "w", encoding="utf-8") as archivo:
            for i in range(1, cantidad_lineas + 1):
                linea = f"Línea {i}"
                archivo.write(linea + "\n")
                contenido_generado.append(linea)

        return "\n".join(contenido_generado)


class InterfazEscribirArchivo:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Escritura de Archivo - Ejercicio Pág. 427")
        self.root.geometry("500x430")
        self.root.resizable(False, False)

        tk.Label(
            root, text="Escritor de Archivo (prueba.txt)", font=("Arial", 14, "bold")
        ).pack(pady=10)

        frame_config = tk.Frame(root)
        frame_config.pack(padx=15, pady=5, fill="x")

        tk.Label(frame_config, text="Archivo:", font=("Arial", 10)).grid(
            row=0, column=0, sticky="w", pady=4
        )
        self.entry_ruta = tk.Entry(frame_config, width=38, font=("Arial", 10))
        self.entry_ruta.insert(0, os.path.abspath("prueba.txt"))
        self.entry_ruta.grid(row=0, column=1, padx=5, pady=4)

        btn_carpeta = tk.Button(
            frame_config, text="Guardar en...", command=self.seleccionar_destino, width=10
        )
        btn_carpeta.grid(row=0, column=2, pady=4)

        tk.Label(frame_config, text="N° de líneas:", font=("Arial", 10)).grid(
            row=1, column=0, sticky="w", pady=4
        )
        self.entry_lineas = tk.Entry(frame_config, width=15, font=("Arial", 10))
        self.entry_lineas.insert(0, "5")
        self.entry_lineas.grid(row=1, column=1, sticky="w", padx=5, pady=4)

        frame_botones = tk.Frame(root)
        frame_botones.pack(pady=10)

        btn_escribir = tk.Button(
            frame_botones,
            text="Crear y Escribir Archivo",
            command=self.ejecutar_escritura,
            bg="#2E7D32",
            fg="white",
            font=("Arial", 10, "bold"),
            width=22,
        )
        btn_escribir.grid(row=0, column=0, padx=6)

        btn_limpiar = tk.Button(
            frame_botones,
            text="Limpiar Vista",
            command=self.limpiar_vista,
            width=14,
        )
        btn_limpiar.grid(row=0, column=1, padx=6)

        tk.Label(
            root, text="Contenido escrito en el archivo:", font=("Arial", 10, "bold")
        ).pack(anchor="w", padx=18)

        self.txt_vista = scrolledtext.ScrolledText(
            root, width=56, height=12, font=("Consolas", 10), state="disabled"
        )
        self.txt_vista.pack(padx=15, pady=5)

    def seleccionar_destino(self):
        ruta = filedialog.asksaveasfilename(
            title="Guardar archivo de texto",
            initialfile="prueba.txt",
            defaultextension=".txt",
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")],
        )
        if ruta:
            self.entry_ruta.delete(0, tk.END)
            self.entry_ruta.insert(0, ruta)

    def ejecutar_escritura(self):
        ruta = self.entry_ruta.get().strip()
        lineas_txt = self.entry_lineas.get().strip()

        if not ruta or not lineas_txt:
            messagebox.showwarning("Campos vacíos", "Complete la ruta y la cantidad de líneas.")
            return

        try:
            cantidad = int(lineas_txt)
            escritor = EscribirArchivo(ruta)
            contenido = escritor.escribir_lineas(cantidad)

            self.txt_vista.config(state="normal")
            self.txt_vista.delete("1.0", tk.END)
            self.txt_vista.insert(tk.END, contenido)
            self.txt_vista.config(state="disabled")

            messagebox.showinfo(
                "Archivo generado",
                f"El archivo '{os.path.basename(ruta)}' se creó correctamente con {cantidad} líneas.",
            )
        except ValueError as e:
            msg = str(e)
            if "invalid literal for int()" in msg:
                msg = "La cantidad de líneas debe ser un número entero."
            messagebox.showerror("Error de validación", msg)
        except IOError as e:
            messagebox.showerror("Error de escritura", f"No se pudo escribir el archivo: {e}")

    def limpiar_vista(self):
        self.txt_vista.config(state="normal")
        self.txt_vista.delete("1.0", tk.END)
        self.txt_vista.config(state="disabled")


def main():
    ventana = tk.Tk()
    app = InterfazEscribirArchivo(ventana)
    ventana.mainloop()


if __name__ == "__main__":
    main()
    