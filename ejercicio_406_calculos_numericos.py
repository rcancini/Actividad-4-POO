import math
import tkinter as tk
from tkinter import messagebox


class CalculosNumericos:
    @staticmethod
    def calcular_logaritmo_neperiano(valor: float) -> float:
        if valor <= 0:
            raise ArithmeticError("El valor debe ser un número positivo para calcular el logaritmo.")
        return math.log(valor)

    @staticmethod
    def calcular_raiz_cuadrada(valor: float) -> float:
        if valor <= 0:
            raise ArithmeticError("El valor debe ser un número positivo para calcular la raíz cuadrada.")
        return math.sqrt(valor)


class InterfazCalculos:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Cálculos Numéricos - Ejercicio Pág. 406")
        self.root.geometry("420x320")
        self.root.resizable(False, False)

        tk.Label(
            root, text="Cálculos Numéricos", font=("Arial", 14, "bold")
        ).pack(pady=12)

        frame_input = tk.Frame(root)
        frame_input.pack(pady=5, padx=20)

        tk.Label(frame_input, text="Ingrese un valor numérico:", font=("Arial", 10)).grid(
            row=0, column=0, padx=5, pady=5
        )
        self.entry_valor = tk.Entry(frame_input, width=20, font=("Arial", 10))
        self.entry_valor.grid(row=0, column=1, padx=5, pady=5)

        frame_botones = tk.Frame(root)
        frame_botones.pack(pady=15)

        btn_calcular = tk.Button(
            frame_botones,
            text="Calcular",
            command=self.ejecutar_calculos,
            bg="#1565C0",
            fg="white",
            font=("Arial", 10, "bold"),
            width=14,
        )
        btn_calcular.grid(row=0, column=0, padx=5)

        btn_limpiar = tk.Button(
            frame_botones,
            text="Limpiar",
            command=self.limpiar_campos,
            width=12,
        )
        btn_limpiar.grid(row=0, column=1, padx=5)

        self.lbl_resultado = tk.Label(
            root,
            text="Los resultados aparecerán aquí.",
            font=("Arial", 10),
            fg="#333333",
            justify="left",
            relief="groove",
            padx=12,
            pady=12,
            width=45,
            height=5,
        )
        self.lbl_resultado.pack(pady=5)

    def ejecutar_calculos(self):
        texto = self.entry_valor.get().strip()

        if not texto:
            messagebox.showwarning("Campo vacío", "Por favor ingrese un número.")
            return

        try:
            valor = float(texto)
            logaritmo = CalculosNumericos.calcular_logaritmo_neperiano(valor)
            raiz = CalculosNumericos.calcular_raiz_cuadrada(valor)

            resultado_texto = (
                f"Valor ingresado: {valor}\n"
                f"Logaritmo neperiano (ln): {logaritmo:.6f}\n"
                f"Raíz cuadrada (√): {raiz:.6f}"
            )
            self.lbl_resultado.config(text=resultado_texto, fg="#0D47A1")
        except ValueError:
            mensaje = "Entrada inválida: debe ingresar un número real (double)."
            self.lbl_resultado.config(text=mensaje, fg="#B71C1C")
            messagebox.showerror("Error de formato", mensaje)
        except ArithmeticError as e:
            self.lbl_resultado.config(text=f"Excepción aritmética:\n{e}", fg="#B71C1C")
            messagebox.showerror("Excepción Aritmética", str(e))

    def limpiar_campos(self):
        self.entry_valor.delete(0, tk.END)
        self.lbl_resultado.config(
            text="Los resultados aparecerán aquí.", fg="#333333"
        )


def main():
    ventana = tk.Tk()
    app = InterfazCalculos(ventana)
    ventana.mainloop()


if __name__ == "__main__":
    main()