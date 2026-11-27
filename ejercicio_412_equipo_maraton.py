import tkinter as tk
from tkinter import messagebox


class Programador:
    def __init__(self, nombre: str, apellidos: str):
        self.nombre = nombre
        self.apellidos = apellidos

    def __str__(self) -> str:
        return f"{self.nombre} {self.apellidos}"


class EquipoMaratonProgramacion:
    def __init__(self, nombre_equipo: str, universidad: str, lenguaje_programacion: str, tamano_equipo: int):
        if tamano_equipo < 2 or tamano_equipo > 3:
            raise ValueError("El tamaño del equipo debe ser mínimo 2 y máximo 3 programadores.")
        self.nombre_equipo = nombre_equipo
        self.universidad = universidad
        self.lenguaje_programacion = lenguaje_programacion
        self.tamano_equipo = tamano_equipo
        self.programadores: list[Programador] = []

    def esta_lleno(self) -> bool:
        return len(self.programadores) >= self.tamano_equipo

    def anadir(self, programador: Programador) -> None:
        if self.esta_lleno():
            raise OverflowError("El equipo está completo. No se pueden añadir más programadores.")
        self.programadores.append(programador)

    @staticmethod
    def validar_campo(campo: str) -> None:
        if not campo.strip():
            raise ValueError("El campo no puede estar vacío.")
        if any(caracter.isdigit() for caracter in campo):
            raise ValueError("El campo no puede contener datos numéricos.")
        if not all(caracter.isalpha() or caracter.isspace() for caracter in campo):
            raise ValueError("El campo debe contener solo texto.")
        if len(campo) >= 20:
            raise ValueError("La longitud del campo no debe ser igual o superior a 20 caracteres.")


class InterfazEquipoMaraton:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Maratón de Programación - Ejercicio Pág. 412")
        self.root.geometry("480x540")
        self.root.resizable(False, False)
        self.equipo: EquipoMaratonProgramacion | None = None

        tk.Label(
            root, text="Registro de Equipo - Maratón", font=("Arial", 14, "bold")
        ).pack(pady=10)

        frame_equipo = tk.LabelFrame(root, text="Datos del Equipo", font=("Arial", 10, "bold"), padx=10, pady=8)
        frame_equipo.pack(padx=15, pady=5, fill="x")

        tk.Label(frame_equipo, text="Nombre del equipo:").grid(row=0, column=0, sticky="w", pady=3)
        self.entry_nombre_eq = tk.Entry(frame_equipo, width=30)
        self.entry_nombre_eq.grid(row=0, column=1, pady=3)

        tk.Label(frame_equipo, text="Universidad:").grid(row=1, column=0, sticky="w", pady=3)
        self.entry_universidad = tk.Entry(frame_equipo, width=30)
        self.entry_universidad.grid(row=1, column=1, pady=3)

        tk.Label(frame_equipo, text="Lenguaje:").grid(row=2, column=0, sticky="w", pady=3)
        self.entry_lenguaje = tk.Entry(frame_equipo, width=30)
        self.entry_lenguaje.grid(row=2, column=1, pady=3)

        tk.Label(frame_equipo, text="Tamaño (2 o 3):").grid(row=3, column=0, sticky="w", pady=3)
        self.entry_tamano = tk.Entry(frame_equipo, width=30)
        self.entry_tamano.grid(row=3, column=1, pady=3)

        btn_crear_equipo = tk.Button(
            frame_equipo,
            text="Crear Equipo",
            command=self.crear_equipo,
            bg="#1565C0",
            fg="white",
            font=("Arial", 9, "bold"),
            width=18,
        )
        btn_crear_equipo.grid(row=4, column=0, columnspan=2, pady=8)

        frame_prog = tk.LabelFrame(root, text="Añadir Programador", font=("Arial", 10, "bold"), padx=10, pady=8)
        frame_prog.pack(padx=15, pady=5, fill="x")

        tk.Label(frame_prog, text="Nombre:").grid(row=0, column=0, sticky="w", pady=3)
        self.entry_nombre_prog = tk.Entry(frame_prog, width=30, state="disabled")
        self.entry_nombre_prog.grid(row=0, column=1, pady=3)

        tk.Label(frame_prog, text="Apellidos:").grid(row=1, column=0, sticky="w", pady=3)
        self.entry_apellidos_prog = tk.Entry(frame_prog, width=30, state="disabled")
        self.entry_apellidos_prog.grid(row=1, column=1, pady=3)

        self.btn_anadir_prog = tk.Button(
            frame_prog,
            text="Añadir Programador",
            command=self.anadir_programador,
            bg="#2E7D32",
            fg="white",
            font=("Arial", 9, "bold"),
            width=18,
            state="disabled",
        )
        self.btn_anadir_prog.grid(row=2, column=0, columnspan=2, pady=8)

        self.lbl_estado = tk.Label(
            root,
            text="Cree un equipo para comenzar a registrar programadores.",
            font=("Arial", 9),
            justify="left",
            relief="groove",
            padx=10,
            pady=10,
            width=58,
            height=8,
            anchor="nw",
        )
        self.lbl_estado.pack(padx=15, pady=8)

        btn_reiniciar = tk.Button(root, text="Reiniciar Todo", command=self.reiniciar, width=15)
        btn_reiniciar.pack(pady=2)

    def crear_equipo(self):
        nombre_eq = self.entry_nombre_eq.get().strip()
        universidad = self.entry_universidad.get().strip()
        lenguaje = self.entry_lenguaje.get().strip()
        tamano_txt = self.entry_tamano.get().strip()

        if not nombre_eq or not universidad or not lenguaje or not tamano_txt:
            messagebox.showwarning("Campos vacíos", "Complete todos los datos del equipo.")
            return

        try:
            tamano = int(tamano_txt)
            self.equipo = EquipoMaratonProgramacion(nombre_eq, universidad, lenguaje, tamano)

            self.entry_nombre_eq.config(state="disabled")
            self.entry_universidad.config(state="disabled")
            self.entry_lenguaje.config(state="disabled")
            self.entry_tamano.config(state="disabled")

            self.entry_nombre_prog.config(state="normal")
            self.entry_apellidos_prog.config(state="normal")
            self.btn_anadir_prog.config(state="normal")

            self.actualizar_resumen()
            messagebox.showinfo("Equipo creado", f"Equipo '{nombre_eq}' creado exitosamente.")
        except ValueError as e:
            msg = str(e)
            if "invalid literal for int()" in msg:
                msg = "El tamaño del equipo debe ser un número entero (2 o 3)."
            messagebox.showerror("Error al crear equipo", msg)

    def anadir_programador(self):
        if self.equipo is None:
            return

        nombre = self.entry_nombre_prog.get().strip()
        apellidos = self.entry_apellidos_prog.get().strip()

        try:
            EquipoMaratonProgramacion.validar_campo(nombre)
            EquipoMaratonProgramacion.validar_campo(apellidos)
            programador = Programador(nombre, apellidos)
            self.equipo.anadir(programador)

            self.entry_nombre_prog.delete(0, tk.END)
            self.entry_apellidos_prog.delete(0, tk.END)
            self.actualizar_resumen()

            if self.equipo.esta_lleno():
                messagebox.showinfo("Equipo completo", "Se ha alcanzado el tamaño máximo del equipo.")
        except (ValueError, OverflowError) as e:
            messagebox.showerror("Excepción", str(e))

    def actualizar_resumen(self):
        if self.equipo is None:
            return
        estado_lleno = "SÍ" if self.equipo.esta_lleno() else "NO"
        lista_progs = "\n".join(
            f"  {i + 1}. {p}" for i, p in enumerate(self.equipo.programadores)
        )
        if not lista_progs:
            lista_progs = "  (Sin programadores registrados)"

        texto = (
            f"Equipo: {self.equipo.nombre_equipo} | Univ: {self.equipo.universidad}\n"
            f"Lenguaje: {self.equipo.lenguaje_programacion} | Cupos: {len(self.equipo.programadores)}/{self.equipo.tamano_equipo} | Completo: {estado_lleno}\n"
            f"Integrantes:\n{lista_progs}"
        )
        self.lbl_estado.config(text=texto)

    def reiniciar(self):
        self.equipo = None
        for entry in (
            self.entry_nombre_eq,
            self.entry_universidad,
            self.entry_lenguaje,
            self.entry_tamano,
        ):
            entry.config(state="normal")
            entry.delete(0, tk.END)

        for entry in (self.entry_nombre_prog, self.entry_apellidos_prog):
            entry.config(state="normal")
            entry.delete(0, tk.END)
            entry.config(state="disabled")

        self.btn_anadir_prog.config(state="disabled")
        self.lbl_estado.config(text="Cree un equipo para comenzar a registrar programadores.")


def main():
    ventana = tk.Tk()
    app = InterfazEquipoMaraton(ventana)
    ventana.mainloop()


if __name__ == "__main__":
    main()