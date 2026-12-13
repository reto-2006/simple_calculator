import tkinter as tk
def calculate(op):
    try:
        n1 = float(entry1.get())
        n2 = float(entry2.get())

        if op == "+":
            result = n1 + n2
        elif op == "-":
            result = n1 - n2
        elif op == "/":
            if n2 == 0:
                label_result.config(text="لا يمكن القسمة على صفر")
                return
            result = n1 / n2
        elif op == "*":
            result = n1 * n2

        label_result.config(text=f"الناتج={result}")
    except ValueError:
        label_result.config(text="الرجاء إدخال أرقام صحيحة")
window = tk.Tk()
window.title("آلة حاسبة بسيطة")
window.geometry("300x250")
tk.Label(window, text="الرقم الأول:").pack()
entry1 = tk.Entry(window)
entry1.pack()
tk.Label(window, text="الرقم الثاني:").pack()
entry2 = tk.Entry(window)
entry2.pack()
frame = tk.Frame(window)
frame.pack(pady=15)
for op in ["+", "-", "*", "/"]:
    tk.Button(
        frame,
        text=op,
        width=4,
        command=lambda o=op: calculate(o)
    ).pack(side=tk.LEFT, padx=5)
label_result = tk.Label(window, text="الناتج=0", font=("Arial", 12, "bold"))
label_result.pack(pady=10)
window.mainloop()
