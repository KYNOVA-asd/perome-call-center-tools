"""
Vista demo para portafolio: flujo de SMS automatizados.

No envia SMS, no usa ADB y no contiene datos reales.
Sirve para tomar capturas y explicar el proceso de forma segura.
"""

from tkinter import Tk, StringVar, Text, END, ttk


CONTACTOS_DEMO = [
    ("Cliente demo uno", "5550000001"),
    ("Cliente demo dos", "5550000002"),
    ("Cliente demo tres", "5550000003"),
]


def crear_mensaje(nombre):
    return (
        f"Hola {nombre}, tenemos informacion pendiente para compartirle. "
        "Responda ME INTERESA y un asesor le dara seguimiento."
    )


def render_preview(output, estado):
    output.delete("1.0", END)
    output.insert(END, "PREVISUALIZACION DEL FLUJO\n")
    output.insert(END, "=========================\n\n")

    for indice, (nombre, telefono) in enumerate(CONTACTOS_DEMO, start=1):
        output.insert(END, f"Contacto {indice}\n")
        output.insert(END, f"Nombre: {nombre}\n")
        output.insert(END, f"Telefono: {telefono}\n")
        output.insert(END, f"Mensaje: {crear_mensaje(nombre)}\n")
        output.insert(END, "Estado: listo para revision manual\n\n")

    estado.set("Demo generada. No se envio ningun SMS.")


def copiar_bat_demo(output, estado):
    bloques = []
    for indice, (nombre, telefono) in enumerate(CONTACTOS_DEMO, start=1):
        bloques.append(f"set CONTACTO{indice}={nombre.upper()},{telefono}")
    bloques.append(f"set TOTAL={len(CONTACTOS_DEMO)}")

    output.delete("1.0", END)
    output.insert(END, "\n".join(bloques))
    estado.set("Bloques demo listos para copiar.")


def main():
    app = Tk()
    app.title("SMS Automation Preview - Demo")
    app.geometry("860x560")
    app.configure(bg="#f6f2ea")

    style = ttk.Style()
    style.theme_use("clam")
    style.configure("TFrame", background="#f6f2ea")
    style.configure("TLabel", background="#f6f2ea", foreground="#243021", font=("Segoe UI", 10))
    style.configure("Title.TLabel", font=("Segoe UI", 22, "bold"))
    style.configure("Accent.TButton", font=("Segoe UI", 10, "bold"), padding=10)

    estado = StringVar(value="Demo segura para portafolio.")

    root = ttk.Frame(app, padding=24)
    root.pack(fill="both", expand=True)

    ttk.Label(root, text="Flujo demo de SMS automatizados", style="Title.TLabel").pack(anchor="w")
    ttk.Label(
        root,
        text="Previsualiza contactos, mensaje y pasos sin enviar informacion real.",
    ).pack(anchor="w", pady=(6, 18))

    actions = ttk.Frame(root)
    actions.pack(fill="x", pady=(0, 14))

    output = Text(root, height=18, wrap="word", bg="#fffdf8", fg="#243021", relief="solid", bd=1)
    output.pack(fill="both", expand=True)

    ttk.Button(
        actions,
        text="Generar preview",
        style="Accent.TButton",
        command=lambda: render_preview(output, estado),
    ).pack(side="left", padx=(0, 10))

    ttk.Button(
        actions,
        text="Ver bloques .BAT demo",
        style="Accent.TButton",
        command=lambda: copiar_bat_demo(output, estado),
    ).pack(side="left")

    ttk.Label(root, textvariable=estado).pack(anchor="w", pady=(12, 0))

    render_preview(output, estado)
    app.mainloop()


if __name__ == "__main__":
    main()
