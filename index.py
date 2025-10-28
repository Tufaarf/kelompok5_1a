import tkinter as tk
from tkinter import ttk, messagebox

def get_category_and_color(bmi):
    if bmi < 18.5:
        return "Kekurangan berat badan", "#3498DB"
    elif 18.5 <= bmi < 24.9:
        return "Berat badan normal (ideal)", "#2ECC71"
    elif 25.0 <= bmi < 29.9:
        return "Kelebihan berat badan", "#F39C12"
    else:
        return "Obesitas", "#E74C3C"

def calculate_bmi():
    try:
        weight_str = weight_entry.get()
        height_str = height_entry.get()

        if not weight_str or not height_str:
            messagebox.showwarning("Input Kosong", "Mohon isi berat dan tinggi badan Anda.")
            return

        weight = float(weight_str)
        height_cm = float(height_str)

        if weight <= 0 or height_cm <= 0:
            messagebox.showerror("Input Tidak Valid", "Berat dan tinggi badan harus bernilai positif (lebih dari 0).")
            return

        height_m = height_cm / 100
        bmi = weight / (height_m ** 2)

        category, color = get_category_and_color(bmi)

        bmi_result_var.set(f"{bmi:.2f}")
        category_result_var.set(category)
        category_result_label.config(foreground=color)
        result_frame.grid(row=4, column=0, columnspan=2, pady=(20, 10), sticky="ew")

    except ValueError:
        messagebox.showerror("Input Tidak Valid", "Mohon masukkan angka yang valid untuk berat dan tinggi.")
    except ZeroDivisionError:
        messagebox.showerror("Input Tidak Valid", "Tinggi badan tidak boleh nol (0).")

def clear_fields():
    weight_entry.delete(0, 'end')
    height_entry.delete(0, 'end')
    bmi_result_var.set("")
    category_result_var.set("")
    result_frame.grid_forget()
    weight_entry.focus()

root = tk.Tk()
root.title("Kalkulator Indeks Massa Tubuh (BMI)")
root.geometry("420x480")
root.resizable(False, False)
root.config(bg="#F5F5F5")

style = ttk.Style(root)
style.theme_use("clam")

style.configure("TFrame", background="#F5F5F5")
style.configure("TLabel", background="#F5F5F5", font=("Arial", 11))
style.configure("Title.TLabel", font=("Arial", 16, "bold"))
style.configure("TButton", font=("Arial", 11, "bold"), padding=10)
style.configure("TEntry", font=("Arial", 11))
style.configure("ResultHeader.TLabel", background="white", font=("Arial", 11))
style.configure("Result.TLabel", background="white", font=("Arial", 18, "bold"))
style.configure("Category.TLabel", background="white", font=("Arial", 12, "italic"))
style.configure("Result.TFrame", background="white")

main_frame = ttk.Frame(root, padding="20 20 20 20")
main_frame.pack(expand=True, fill="both")

title_label = ttk.Label(main_frame, text="Kalkulator BMI", style="Title.TLabel")
title_label.grid(row=0, column=0, columnspan=2, pady=(0, 25))

weight_label = ttk.Label(main_frame, text="Berat Badan (kg):")
weight_label.grid(row=1, column=0, sticky="w", padx=5, pady=10)

weight_entry = ttk.Entry(main_frame, width=25, font=("Arial", 11))
weight_entry.grid(row=1, column=1, sticky="ew", padx=5, pady=10)

height_label = ttk.Label(main_frame, text="Tinggi Badan (cm):")
height_label.grid(row=2, column=0, sticky="w", padx=5, pady=10)

height_entry = ttk.Entry(main_frame, width=25, font=("Arial", 11))
height_entry.grid(row=2, column=1, sticky="ew", padx=5, pady=10)

button_frame = ttk.Frame(main_frame)
button_frame.grid(row=3, column=0, columnspan=2, pady=20)

calculate_button = ttk.Button(button_frame, text="Hitung BMI", command=calculate_bmi)
calculate_button.pack(side="left", padx=10)

clear_button = ttk.Button(button_frame, text="Bersihkan", command=clear_fields)
clear_button.pack(side="left", padx=10)

result_frame = ttk.Frame(main_frame, padding="15 15 15 15", relief="groove", style="Result.TFrame")

bmi_label = ttk.Label(result_frame, text="Indeks Massa Tubuh Anda:", style="ResultHeader.TLabel")
bmi_label.pack(pady=5)

bmi_result_var = tk.StringVar()
bmi_result_label = ttk.Label(result_frame, textvariable=bmi_result_var, style="Result.TLabel")
bmi_result_label.pack(pady=(5, 15))

category_label = ttk.Label(result_frame, text="Kategori Kesehatan:", style="ResultHeader.TLabel")
category_label.pack(pady=5)

category_result_var = tk.StringVar()
category_result_label = ttk.Label(result_frame, textvariable=category_result_var, style="Category.TLabel")
category_result_label.pack(pady=5)

result_frame.grid_forget()

weight_entry.focus()
root.mainloop()