import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from datetime import datetime, timedelta
import struct

def decode_bytes():
    hex_str = entry_bytes.get().replace(' ', '')
    try:
        if len(hex_str) != 16:
            raise ValueError("Требуется ровно 8 байт (16 hex-символов).")
        byte_data = bytes.fromhex(hex_str)
        ole_days = struct.unpack('<d', byte_data)[0]
        base_date = datetime(1899, 12, 30)
        dt = base_date + timedelta(days=ole_days)
        entry_result_date.delete(0, tk.END)
        entry_result_date.insert(0, dt.strftime('%d.%m.%Y %H:%M:%S'))
    except Exception as e:
        messagebox.showerror("Ошибка", str(e))

def encode_date():
    date_str = entry_date.get()
    try:
        # Можно изменить формат на желаемый
        dt = datetime.strptime(date_str, '%d.%m.%Y')
        base_date = datetime(1899, 12, 30)
        delta = dt - base_date
        ole_days = float(delta.days)
        ole_bytes = struct.pack('<d', ole_days)
        hex_result = ole_bytes.hex()
        # Для красоты: разбиваем по 2 символа (байтам)
        formatted = ' '.join(hex_result[i:i+2] for i in range(0, 16, 2))
        entry_result_bytes.delete(0, tk.END)
        entry_result_bytes.insert(0, formatted)
    except Exception as e:
        messagebox.showerror("Ошибка", str(e))

root = tk.Tk()
root.title("OLE Automation Date ↔ HEX Converter")

frame = ttk.Frame(root, padding=10)
frame.pack(fill=tk.BOTH, expand=True)

# Байты → дата
ttk.Label(frame, text="Ввод 8 байт (hex, 16 символов):").grid(row=0, column=0, sticky='e')
entry_bytes = ttk.Entry(frame, width=30)
entry_bytes.grid(row=0, column=1)
ttk.Button(frame, text="Расшифровать в дату", command=decode_bytes).grid(row=0, column=2)

ttk.Label(frame, text="Результат (дата):").grid(row=1, column=0, sticky='e')
entry_result_date = ttk.Entry(frame, width=25)
entry_result_date.grid(row=1, column=1, columnspan=2, sticky='w')

# Дата → байты
ttk.Label(frame, text="Ввод даты (дд.мм.гггг):").grid(row=2, column=0, sticky='e')
entry_date = ttk.Entry(frame, width=15)
entry_date.grid(row=2, column=1)
ttk.Button(frame, text="Закодировать в байты", command=encode_date).grid(row=2, column=2)

ttk.Label(frame, text="Результат (hex байты):").grid(row=3, column=0, sticky='e')
entry_result_bytes = ttk.Entry(frame, width=30)
entry_result_bytes.grid(row=3, column=1, columnspan=2, sticky='w')

root.mainloop()
