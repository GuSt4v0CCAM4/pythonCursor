import tkinter as tk
from tkinter import filedialog, messagebox

class EditorNotas(tk.Tk):
    def __init__(self):
        super().__init__()
        # Configuración de la ventana principal
        self.title("Editor de Notas Pro")
        self.geometry("800x600")

        # 1. Crear el área de texto
        # El widget Text permite múltiples líneas. 
        # undo=True permite usar Ctrl+Z para deshacer.
        self.text_area = tk.Text(self, undo=True, font=("Arial", 12))
        self.text_area.pack(expand=True, fill=tk.BOTH)

        # 2. Crear el menú
        self.crear_menu()

    def crear_menu(self):
        menubar = tk.Menu(self)
        
        # Submenú Archivo
        filemenu = tk.Menu(menubar, tearoff=0)
        filemenu.add_command(label="Nuevo", command=self.nuevo_archivo)
        filemenu.add_command(label="Abrir", command=self.abrir_archivo)
        filemenu.add_command(label="Guardar", command=self.guardar_archivo)
        filemenu.add_separator()
        filemenu.add_command(label="Salir", command=self.quit)
        
        # Cascada de menú
        menubar.add_cascade(label="Archivo", menu=filemenu)
        
        # Configurar la ventana con este menú
        self.config(menu=menubar)

    def nuevo_archivo(self):
        """Limpia el área de texto para una nueva nota."""
        if messagebox.askyesno("Nuevo", "¿Deseas borrar el contenido actual?"):
            self.text_area.delete(1.0, tk.END)

    def abrir_archivo(self):
        """Abre un explorador de archivos y carga el contenido en el editor."""
        filepath = filedialog.askopenfilename(
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")]
        )
        if not filepath:
            return
        
        try:
            with open(filepath, "r", encoding="utf-8") as file:
                contenido = file.read()
            self.text_area.delete(1.0, tk.END)
            self.text_area.insert(tk.END, contenido)
            self.title(f"Editor de Notas - {filepath}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir el archivo:\n{e}")

    def guardar_archivo(self):
        """Guarda el contenido del área de texto en un archivo .txt."""
        filepath = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")]
        )
        if not filepath:
            return
        
        try:
            contenido = self.text_area.get(1.0, tk.END)
            with open(filepath, "w", encoding="utf-8") as file:
                file.write(contenido)
            messagebox.showinfo("Guardado", "Archivo guardado exitosamente.")
            self.title(f"Editor de Notas - {filepath}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar el archivo:\n{e}")

if __name__ == "__main__":
    # Iniciar la aplicación
    app = EditorNotas()
    app.mainloop()