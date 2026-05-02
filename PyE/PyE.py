import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
import numpy as np
import os

materias_por_semestre = {
    "1": ["Fisica", "Programacion Estructurada", "Matematicas discretas", 
          "Fundamentos de matematicas", "Metodologia de la programacion", 
          "Taller de competencias informacionales"],
    "2": ["Algebra lineal", "Estructura de Datos", "Calculo diferencial", 
          "PROGRAMACION ORIENTADA A OBJETOS", "ELECTRICIDAD Y ELECTRONICA", 
          "TALLER DE METODOLOGIA DE LA INVESTIGACION"],
    "3": ["METODOS NUMERICOS", "CALCULO INTEGRAL", "SISTEMAS DIGITALES", 
          "DISEÑO DE BASES DE DATOS", "DESARROLLO HUMANO", 
          "PROGRAMACION AVANZADA","TALLER DE DESARROLLO 1"]
}

entries_materias = {}

def generar_campos(event):
    for widget in frame_dinamico.winfo_children():
        widget.destroy()
    entries_materias.clear()
    
    semestre = combo_semestre.get()
    materias = materias_por_semestre.get(semestre, [])
    
    for i, materia in enumerate(materias):
        label = tk.Label(frame_dinamico, text=f"{materia}:")
        label.grid(row=i, column=0, sticky="w", padx=5, pady=2)
        entry = tk.Entry(frame_dinamico, width=20)
        entry.grid(row=i, column=1, padx=5, pady=2)
        entries_materias[materia] = entry

    label_prom = tk.Label(frame_dinamico, text="Promedio General:", font=("Arial", 10, "bold"))
    label_prom.grid(row=len(materias), column=0, sticky="w", padx=5, pady=5)
    global entry_promedio
    entry_promedio = tk.Entry(frame_dinamico, width=20)
    entry_promedio.grid(row=len(materias), column=1, padx=5, pady=5)

def guardar_y_analizar():
    nombre = entry_nombre.get()
    promedio = entry_promedio.get()
    asistencia = combo_asistencia.get()
    horas = entry_horas.get()
    plataformas = entry_plataformas.get()
    laboral = combo_laboral.get()
    carrera = combo_carrera.get()
    semestre = combo_semestre.get()
    
    if not nombre or not promedio:
        messagebox.showwarning("Error", "Llena el nombre y el promedio")
        return

    try:
        valor_promedio = float(promedio)
        if valor_promedio < 70:
            resultado = "RIESGO ACADEMICO"
        else:
            resultado = "NORMAL"
        
        fila = {
            "Alumno": nombre,
            "Carrera": carrera,
            "Semestre": semestre,
            "Promedio": valor_promedio,
            "Asistencia": asistencia,
            "Horas de estudio": horas,
            "Plataformas": plataformas,
            "Situación laboral": laboral,
            "Estado": resultado
        }
        
        archivo = "analisis_academico.csv"
        if not os.path.exists(archivo):
            pd.DataFrame([fila]).to_csv(archivo, index=False)
        else:
            df = pd.read_csv(archivo)
            df = pd.concat([df, pd.DataFrame([fila])], ignore_index=True)
            df.to_csv(archivo, index=False)
        
        df = pd.read_csv(archivo)

        valores_defecto = {
            "Alumno": "Sin nombre",
            "Carrera": "No especificada",
            "Semestre": "No definido",
            "Promedio": 0,
            "Horas de estudio": 0,
            "Plataformas": "Ninguna",
            "Situación laboral": "No definida",
            "Asistencia": "0-25%",
            "Estado": "No definido"
        }
        df.fillna(value=valores_defecto, inplace=True)
        
        def asistencia_to_num(rango):
            if rango == "0-25%": return 0.125
            elif rango == "26-50%": return 0.375
            elif rango == "51-75%": return 0.625
            elif rango == "76-100%": return 0.88
            return np.nan
        df["Asistencia_num"] = df["Asistencia"].apply(asistencia_to_num)
        
        prom_carrera = df.groupby("Carrera")["Promedio"].mean()
        prom_semestre = df.groupby("Semestre")["Promedio"].mean()
        
        resumen = (
            f"Alumno: {nombre}\n"
            f"Carrera: {carrera}\n"
            f"Asistencia: {asistencia}\n"
            f"Horas de estudio: {horas}\n"
            f"Plataformas: {plataformas}\n"
            f"Situación laboral: {laboral}\n"
            f"Promedio: {valor_promedio}\n"
            f"Estado: {resultado}\n\n"
            f"--- Estadísticas ---\n"
            f"Promedio por carrera:\n{prom_carrera}\n\n"
            f"Promedio por semestre:\n{prom_semestre}\n"
        )
        
        messagebox.showinfo("Análisis Académico", resumen)
        
    except ValueError:
        messagebox.showerror("Error", "El promedio debe ser un número")

ventana = tk.Tk()
ventana.title("Sistema de Análisis Académico")
ventana.geometry("600x650")

frame_form = tk.Frame(ventana)
frame_form.pack(pady=10)

tk.Label(frame_form, text="Matricula:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
entry_nombre = tk.Entry(frame_form, width=25)
entry_nombre.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_form, text="Carrera:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
combo_carrera = ttk.Combobox(frame_form, values=["LIDTS", "LSC"], state="readonly", width=22)
combo_carrera.grid(row=1, column=1, padx=5, pady=5)

tk.Label(frame_form, text="Situación laboral:").grid(row=2, column=0, sticky="w", padx=5, pady=5)
combo_laboral = ttk.Combobox(frame_form, values=["Trabaja", "No trabaja"], state="readonly", width=22)
combo_laboral.grid(row=2, column=1, padx=5, pady=5)

tk.Label(frame_form, text="Horas de estudio:").grid(row=3, column=0, sticky="w", padx=5, pady=5)
entry_horas = tk.Entry(frame_form, width=25)
entry_horas.grid(row=3, column=1, padx=5, pady=5)

tk.Label(frame_form, text="Plataformas educativas:").grid(row=4, column=0, sticky="w", padx=5, pady=5)
entry_plataformas = tk.Entry(frame_form, width=25)
entry_plataformas.grid(row=4, column=1, padx=5, pady=5)

tk.Label(frame_form, text="Asistencia (%):").grid(row=5, column=0, sticky="w", padx=5, pady=5)
combo_asistencia = ttk.Combobox(frame_form, values=["0-25%", "26-50%", "51-75%", "76-100%"], state="readonly", width=22)
combo_asistencia.grid(row=5, column=1, padx=5, pady=5)

tk.Label(frame_form, text="Selecciona Semestre:").grid(row=6, column=0, sticky="w", padx=5, pady=5)
combo_semestre = ttk.Combobox(frame_form, values=["1", "2", "3"], state="readonly", width=22)
combo_semestre.grid(row=6, column=1, padx=5, pady=5)
combo_semestre.bind("<<ComboboxSelected>>", generar_campos)

frame_dinamico = tk.Frame(ventana)
frame_dinamico.pack(pady=10)

btn_analizar = tk.Button(ventana, text="Guardar y Analizar", command=guardar_y_analizar, bg="blue", fg="white", width=20)
btn_analizar.pack(pady=20)

ventana.mainloop()
