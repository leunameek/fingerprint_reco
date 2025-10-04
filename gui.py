import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import numpy as np
from classify import clasificar_huella

class InterfazHuella:
    def __init__(self, root):
        self.root = root
        self.root.title("Reconocimiento de Huellas")
        
        self.dificultad_var = tk.StringVar(value='easy')
        tk.Label(root, text="Seleccionar Nivel de Dificultad:").pack()
        dificultades = ['easy', 'medium', 'hard', 'real']
        for diff in dificultades:
            tk.Radiobutton(root, text=diff.capitalize(), variable=self.dificultad_var, value=diff).pack()
        
        tk.Button(root, text="Cargar Imagen de Huella", command=self.cargar_imagen).pack()
        
        tk.Button(root, text="Cargar desde Dataset", command=self.cargar_desde_dataset).pack()
        
        self.etiqueta_imagen = tk.Label(root)
        self.etiqueta_imagen.pack()
        
        self.etiqueta_resultado = tk.Label(root, text="", font=("Arial", 14))
        self.etiqueta_resultado.pack()
        
        self.imagen_actual = None
    
    def cargar_imagen(self):
        ruta_archivo = filedialog.askopenfilename(filetypes=[("Archivos de imagen", "*.png *.jpg *.jpeg *.bmp")])
        if ruta_archivo:
            try:
                img = Image.open(ruta_archivo).convert('L').resize((90, 90))
                self.imagen_actual = np.array(img)
                self.mostrar_imagen(img)
                self.clasificar_y_mostrar()
            except Exception as e:
                messagebox.showerror("Error", f"Falló al cargar imagen: {e}")
    
    def cargar_desde_dataset(self):
        diff = self.dificultad_var.get()
        try:
            x = np.load(f'dataset/x_{diff}.npz')['data']
            idx = np.random.randint(len(x))
            arreglo_img = x[idx].squeeze()
            img = Image.fromarray(arreglo_img.astype('uint8'), mode='L')
            self.imagen_actual = arreglo_img
            self.mostrar_imagen(img)
            self.clasificar_y_mostrar()
        except Exception as e:
            messagebox.showerror("Error", f"Falló al cargar desde dataset: {e}")
    
    def mostrar_imagen(self, img):
        img_tk = ImageTk.PhotoImage(img.resize((200, 200)))
        self.etiqueta_imagen.config(image=img_tk)
        self.etiqueta_imagen.image = img_tk
    
    def clasificar_y_mostrar(self):
        if self.imagen_actual is not None:
            mano, dedo = clasificar_huella(self.imagen_actual)
            self.etiqueta_resultado.config(text=f"Mano: {mano}\nDedo: {dedo}")

if __name__ == "__main__":
    root = tk.Tk()
    app = InterfazHuella(root)
    root.mainloop()