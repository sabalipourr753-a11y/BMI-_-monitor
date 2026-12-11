import tkinter as tk
from tkinter import messagebox, ttk

# --- ۱. ساختار داده‌ها و لیست حافظه موقت ---
# اطلاعات دانش‌آموزان به‌صورت دیکشنری در این لیست ذخیره می‌شود
students_database = []

def calculate_bmi(height_cm, weight_kg):
    """
    تابع محاسبه‌ی شاخص توده بدنی (BMI)
    فرمول: وزن (کیلوگرم) تقسیم بر مجذور قد (متر)
    """
    if height_cm <= 0 or weight_kg <= 0:
        raise ValueError("قد و وزن باید اعدادی بزرگتر از صفر باشند.")
    
    height_m = height_cm / 100.0
    bmi = weight_kg / (height_m ** 2)
    
    if not (0 < bmi < 100):
        raise ValueError("مقدار BMI محاسبه‌شده نامعتبر است.")
        
    return bmi

def get_bmi_category(bmi):
    """دسته‌بندی وضعیت بدنی بر اساس مقدار BMI"""
    if bmi < 18.5:
        return "کم‌وزن (Underweight)"
    elif 18.5 <= bmi < 25:
        return "نرمال (Normal)"
    elif 25 <= bmi < 30:
        return "اضافه وزن (Overweight)"
    else:
        return "چاق (Obese)"

def add_student_action():
    """تابع کلید ثبت: دریافت مقادیر فرم، اعتبارسنجی و اضافه کردن به جدول"""
    name = entry_name.get().strip()
    height_str = entry_height.get().strip()
    weight_str = entry_weight.get().strip()
    
    # اعتبارسنجی نام خالی نباشد
    if not name:
        messagebox.showerror("خطای ورودی", "لطفاً نام دانش‌آموز را وارد کنید.")
        entry_name.focus()
        return
        
    # اعتبارسنجی اعداد با try/except (الگوی استادی)
    try:
        height_cm = float(height_str)
        weight_kg = float(weight_str)
    except ValueError:
        messagebox.showerror("خطای نوع داده", "قد و وزن حتماً باید اعداد معتبر باشند.")
        return
        
    try:
        bmi = calculate_bmi(height_cm, weight_kg)
    except ValueError as e:
        messagebox.showerror("خطای محاسباتی", str(e))
        return
        
    category = get_bmi_category(bmi)
    
    # ذخیره در ساختار داده (دیکشنری)
    student_record = {
        "name": name,
        "height": height_cm,
        "weight": weight_kg,
        "bmi": round(bmi, 2),
        "category": category
    }
    students_database.append(student_record)
    
    # نمایش در جدول (Treeview)
    tree.insert("", tk.END, values=(
        student_record["name"],
        f"{student_record['height']:.1f}",
        f"{student_record['weight']:.1f}",
        f"{student_record['bmi']}",
        student_record["category"]
    ))
    
    # به‌روزرسانی نوار وضعیت پایین صفحه
    status_label.config(text=f"تعداد کل ثبت‌شده‌ها: {len(students_database)} نفر")
    
    # پاک کردن فرم و فوکوس روی ورودی اول
    entry_name.delete(0, tk.END)
    entry_height.delete(0, tk.END)
    entry_weight.delete(0, tk.END)
    entry_name.focus()

# --- ۲. طراحی رابط کاربری (UI) الهام‌گرفته از مک اپل ---
root = tk.Tk()
root.title("سیستم پایش و ثبت BMI دانش‌آموزان")
root.geometry("750x520")
root.config(bg="#F6F6F6")  # رنگ پس‌زمینه نقره‌ای/خاکستری روشن سبک مک

# تنظیمات استایل دکمه‌ها و عناصر با ttk
style = ttk.Style()
style.theme_use("clam")
style.configure("TButton", background="#007AFF", foreground="white", font=("Tahoma", 10, "bold"), borderwidth=0, focusthickness=0)
style.map("TButton", background=[('active', '#005EC4')])

# کانتینر اصلی فرم (بالای صفحه)
frame_form = tk.LabelFrame(root, text=" ثبت مشخصات دانش‌آموز ", font=("Tahoma", 10, "bold"), bg="#F6F6F6", fg="#333333", padx=15, pady=15)
frame_form.pack(fill="x", padx=20, pady=15)

# برچسب و ورودی نام
lbl_name = tk.Label(frame_form, text="نام و نام خانوادگی:", font=("Tahoma", 9), bg="#F6F6F6", fg="#333333")
lbl_name.grid(row=0, column=0, sticky="w", pady=5)
entry_name = tk.Entry(frame_form, font=("Tahoma", 10), width=22, relief="solid", bd=1)
entry_name.grid(row=0, column=1, padx=10, pady=5)

# برچسب و ورودی قد
lbl_height = tk.Label(frame_form, text="قد (سانتی‌متر):", font=("Tahoma", 9), bg="#F6F6F6", fg="#333333")
lbl_height.grid(row=0, column=2, sticky="w", pady=5)
entry_height = tk.Entry(frame_form, font=("Tahoma", 10), width=12, relief="solid", bd=1)
entry_height.grid(row=0, column=3, padx=10, pady=5)

# برچسب و ورودی وزن
lbl_weight = tk.Label(frame_form, text="وزن (کیلوگرم):", font=("Tahoma", 9), bg="#F6F6F6", fg="#333333")
lbl_weight.grid(row=1, column=0, sticky="w", pady=5)
entry_weight = tk.Entry(frame_form, font=("Tahoma", 10), width=22, relief="solid", bd=1)
entry_weight.grid(row=1, column=1, padx=10, pady=5)

# دکمه‌ی ثبت (رنگ آبیِ مشابه دکمه‌های macOS)
btn_add = ttk.Button(frame_form, text="محاسبه و افزودن به لیست", command=add_student_action)
btn_add.grid(row=1, column=3, padx=10, pady=5, sticky="ew")

# --- ۳. جدول نمایش اطلاعات (Treeview با اسکرول‌بار) ---
frame_table = tk.Frame(root, bg="#F6F6F6")
frame_table.pack(fill="both", expand=True, padx=20, pady=5)

columns = ("name", "height", "weight", "bmi", "category")
tree = ttk.Treeview(frame_table, columns=columns, show="headings", height=8)

tree.heading("name", text="نام دانش‌آموز")
tree.heading("height", text="قد (cm)")
tree.heading("weight", text="وزن (kg)")
tree.heading("bmi", text="شاخص BMI")
tree.heading("category", text="وضعیت بدنی")

tree.column("name", width=180, anchor="center")
tree.column("height", width=100, anchor="center")
tree.column("weight", width=100, anchor="center")
tree.column("bmi", width=100, anchor="center")
tree.column("category", width=180, anchor="center")

scrollbar = ttk.Scrollbar(frame_table, orient="vertical", command=tree.yview)
tree.configure(yscrollcommand=scrollbar.set)

tree.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# --- ۴. نوار وضعیت پایین صفحه ---
status_label = tk.Label(root, text="تعداد کل ثبت‌شده‌ها: 0 نفر", font=("Tahoma", 9), bg="#EAEAEA", fg="#555555", anchor="w", padx=10, pady=5)
status_label.pack(side="bottom", fill="x")

# اجرای برنامه‌ی اصلی
if __name__ == "__main__":
    entry_name.focus()
    root.mainloop()
