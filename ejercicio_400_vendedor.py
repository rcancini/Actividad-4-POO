import tkinter as tk
from tkinter import messagebox


class Vendedor:
    def __init__(self, nombre: str, apellidos: str, edad: int):
        self.verificar_edad(edad)
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = edad

    def verificar_edad(self, edad: int) -> None:
        if edad < 0 or edad > 120:
            raise ValueError("La edad no puede ser negativa ni mayor a 120")
        if edad < 18:
            raise ValueError("El vendedor debe ser mayor de 18 años")

    def imprimir(self) -> str:
        info = (
            f"Nombre: {self.nombre}\n"
            f"Apellidos: {self.apellidos}\n"
            f"Edad: {self.edad} años"
        )
        print(info)
        return info


class InterfazVendedor:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Gestión de Vendedor - Ejercicio Pág. 400")
        self.root.geometry("400x340")
        self.root.resizable(False, False)

        tk.Label(
            root, text="Registro de Vendedor", font=("Arial", 14, "bold")
        ).pack(pady=10)

        frame_form = tk.Frame(root)
        frame_form.pack(pady=5, padx=20, fill="x")

        tk.Label(frame_form, text="Nombre:", font=("Arial", 10)).grid(
            row=0, column=0, sticky="w", pady=5
        )
        self.entry_nombre = tk.Entry(frame_form, width=30)
        self.entry_nombre.grid(row=0, column=1, pady=5)

        tk.Label(frame_form, text="Apellidos:", font=("Arial", 10)).grid(
            row=1, column=0, sticky="w", pady=5
        )
        self.entry_apellidos = tk.Entry(frame_form, width=30)
        self.entry_apellidos.grid(row=1, column=1, pady=5)

        tk.Label(frame_form, text="Edad:", font=("Arial", 10)).grid(
            row=2, column=0, sticky="w", pady=5
        )
        self.entry_edad = tk.Entry(frame_form, width=30)
        self.entry_edad.grid(row=2, column=1, pady=5)

        frame_botones = tk.Frame(root)
        frame_botones.pack(pady=15)

        btn_registrar = tk.Button(
            frame_botones,
            text="Registrar e Imprimir",
            command=self.registrar_vendedor,
            bg="#2E7D32",
            fg="white",
            font=("Arial", 10, "bold"),
            width=18,
        )
        btn_registrar.grid(row=0, column=0, padx=5)

        btn_limpiar = tk.Button(
            frame_botones,
            text="Limpiar",
            command=self.limpiar_campos,
            width=10,
        )
        btn_limpiar.grid(row=0, column=1, padx=5)

        self.lbl_resultado = tk.Label(
            root,
            text="Datos del vendedor aparecerán aquí.",
            font=("Arial", 10),
            fg="#333333",
            justify="left",
            relief="groove",
            padx=10,
            pady=10,
            width=42,
            height=4,
        )
        self.lbl_resultado.pack(pady=5)

    def registrar_vendedor(self):
        nombre = self.entry_nombre.get().strip()
        apellidos = self.entry_apellidos.get().strip()
        edad_texto = self.entry_edad.get().strip()

        if not nombre or not apellidos or not edad_texto:
            messagebox.showwarning(
                "Campos vacíos", "Por favor complete todos los campos."
            )
            return

        try:
            edad = int(edad_texto)
            vendedor = Vendedor(nombre, apellidos, edad)
            datos_formateados = vendedor.imprimir()
            self.lbl_resultado.config(text=datos_formateados, fg="#1B5E20")
            messagebox.showinfo("Éxito", "Vendedor registrado correctamente.")
        except ValueError as e:
            mensaje_error = str(e)
            if "invalid literal for int()" in mensaje_error:
                mensaje_error = "La edad debe ser un número entero válido."
            self.lbl_resultado.config(text=f"Error: {mensaje_error}", fg="#B71C1C")
            messagebox.showerror("Error de validación", mensaje_error)

    def limpiar_campos(self):
        self.entry_nombre.delete(0, tk.END)
        self.entry_apellidos.delete(0, tk.END)
        self.entry_edad.delete(0, tk.END)
        self.lbl_resultado.config(
            text="Datos del vendedor aparecerán aquí.", fg="#333333"
        )


if __name__ == "__main__":
    ventana = tk.Tk()
    app = InterfazVendedor(ventana)
    ventana.mainloop()