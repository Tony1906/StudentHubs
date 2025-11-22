import customtkinter as ctk
import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os

# ================== Cấu hình giao diện ==================
ctk.set_appearance_mode("dark")  # Dark giống macOS
ctk.set_default_color_theme("blue")

# ================== Quản lý dữ liệu ==================
DATA_FILE = "students copy.csv" 

def load_data():
    data = []
    if os.path.exists(DATA_FILE): 
        with open(DATA_FILE, mode = "r", newline="", encoding="utf-8") as f: 
            reader = csv.reader(f)
            for row in reader:
                if row:
                    data.append(row)
    return data

def save_data(data):
    with open(DATA_FILE, "w", newline="", encoding="utf-8") as f: 
        writer = csv.writer(f)
        writer.writerows(data)

# ================== Hàm xử lý ==================
def popup_them_sinhvien(): 
    popup = ctk.CTkToplevel(app) 
    popup.title("➕ Thêm sinh viên") 
    popup.geometry("400x400") 
    popup.grab_set() 

    labels = ["Mã SV", "Họ tên", "Tuổi", "Giới tính", "Chuyên ngành", "Địa chỉ"] 
    entries_local = {}

    form_frame = ctk.CTkFrame(popup, fg_color="transparent")
    form_frame.pack(pady=20, padx=20, fill="both", expand=True)

    for i, label in enumerate(labels):
        lbl = ctk.CTkLabel(form_frame, text=label + ":")
        lbl.grid(row=i, column=0, padx=10, pady=5, sticky="e")
        ent = ctk.CTkEntry(form_frame, placeholder_text=f"Nhập {label.lower()}", width=200)
        ent.grid(row=i, column=1, padx=10, pady=5, sticky="w")
        entries_local[label] = ent

    def luu_popup():
        values = [entry.get() for entry in entries_local.values()]
        if any(v.strip() == "" for v in values):
            messagebox.showwarning("Thiếu thông tin", "Vui lòng nhập đầy đủ thông tin!")
            return

        tree.insert("", "end", values=values)

        # Lưu file CSV
        data = [tree.item(child)["values"] for child in tree.get_children()]
        save_data(data)

        messagebox.showinfo("Thành công", "✅ Đã thêm sinh viên")
        popup.destroy()

    btn_save = ctk.CTkButton(popup, text="💾 Lưu", command=luu_popup, width=120)
    btn_save.pack(pady=10)

def xoa_sinhvien():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Chưa chọn", "Vui lòng chọn sinh viên để xoá!")
        return
    for sel in selected:
        tree.delete(sel)

    # Lưu lại sau khi xoá
    data = [tree.item(child)["values"] for child in tree.get_children()]
    save_data(data)

    messagebox.showinfo("Đã xoá", "🗑 Sinh viên đã được xoá")

def luu_thoat():
    data = [tree.item(child)["values"] for child in tree.get_children()]
    save_data(data)
    app.destroy()

def tim_sinhvien():
    """Tìm kiếm sinh viên theo tiêu chí"""
    keyword = search_entry.get().strip().lower()
    field = search_option.get()

    if not keyword:
        messagebox.showwarning("Thiếu thông tin", "Vui lòng nhập từ khoá tìm kiếm!")
        return

    # Xoá dữ liệu cũ trong bảng
    for item in tree.get_children():
        tree.delete(item)

    # Load lại dữ liệu gốc
    data = load_data()

    # Ánh xạ cột
    field_map = {
        "Mã SV": 0,
        "Họ tên": 1,
        "Tuổi": 2,
        "Giới tính": 3,
        "Chuyên ngành": 4,
        "Địa chỉ": 5,
    }

    idx = field_map[field]

    # Lọc dữ liệu
    filtered = [row for row in data if keyword in str(row[idx]).lower()]

    for row in filtered:
        tree.insert("", "end", values=row)

def hien_thi_all():
    """Hiển thị lại toàn bộ danh sách"""
    for item in tree.get_children():
        tree.delete(item)
    for row in load_data():
        tree.insert("", "end", values=row)

# ================== Giao diện chính ==================
app = ctk.CTk()
app.title("QUẢN LÍ SINH VIÊN")
app.geometry("950x650")
app.attributes("-alpha", 1.5)  

# Frame chính
frame = ctk.CTkFrame(app, corner_radius=15, fg_color="#2b2b2b")
frame.pack(fill="both", expand=True, padx=20, pady=20)

# Tiêu đề
title = ctk.CTkLabel(frame, text="📘 Quản lý sinh viên", font=("Helvetica Neue", 22, "bold"))
title.pack(pady=10)

# Thanh tìm kiếm
search_frame = ctk.CTkFrame(frame, fg_color="transparent")
search_frame.pack(pady=5)

options = ["Mã SV", "Họ tên", "Tuổi", "Giới tính", "Chuyên ngành", "Địa chỉ"]
search_option = ctk.CTkComboBox(search_frame, values=options, width=150)
search_option.set("Họ tên")
search_option.grid(row=0, column=0, padx=10)

search_entry = ctk.CTkEntry(search_frame, placeholder_text="Nhập từ khoá...", width=250)
search_entry.grid(row=0, column=1, padx=10)

btn_search = ctk.CTkButton(search_frame, text="🔍 Tìm", command=tim_sinhvien, width=100)
btn_search.grid(row=0, column=2, padx=10)

btn_showall = ctk.CTkButton(search_frame, text="📂 Hiển thị tất cả", command=hien_thi_all, width=150)
btn_showall.grid(row=0, column=3, padx=10)

# Bảng Treeview
tree_frame = ctk.CTkFrame(frame, fg_color="transparent")
tree_frame.pack(pady=10, fill="both", expand=True)

columns = ("Mã SV", "Họ tên", "Tuổi", "Giới tính", "Chuyên ngành", "Địa chỉ")
tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=12)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor="center", width=130)

tree.pack(fill="both", expand=True)

# Load dữ liệu ban đầu
for row in load_data():
    tree.insert("", "end", values=row)

# Panel nút bấm
btn_frame = ctk.CTkFrame(frame, fg_color="transparent")
btn_frame.pack(pady=15)

btn_add = ctk.CTkButton(btn_frame, text="➕ Thêm", command=popup_them_sinhvien, width=120)
btn_add.grid(row=0, column=0, padx=10)

btn_delete = ctk.CTkButton(btn_frame, text="🗑 Xoá", command=xoa_sinhvien, width=120)
btn_delete.grid(row=0, column=1, padx=10)

btn_save = ctk.CTkButton(btn_frame, text="💾 Lưu & Thoát", command=luu_thoat, width=140)
btn_save.grid(row=0, column=2, padx=10)

app.mainloop()
