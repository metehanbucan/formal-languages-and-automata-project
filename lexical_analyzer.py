import tkinter as tk

def is_valid_identifier(variable):
    keywords = {
        "int", "float", "double", "char", "string", "boolean", 
        "if", "else", "for", "while", "do", "switch", "case", 
        "break", "continue", "return", "class", "public", 
        "private", "protected", "void", "static"
    }

    if not variable or variable.strip() == "":
        return False
    
    if variable in keywords:
        return False
    
    first_char = variable[0]
    if not ("a"<= first_char <="z" or "A"<= first_char <="Z"):
        return False
    
    for char in variable[1:]:
        is_letter = "a"<= char <="z" or "A"<= char <="Z"
        is_digit = "0"<= char <= "9"
        is_underscore = char == "_"
        if not (is_letter or is_digit or is_underscore):
            return False
    
    return True

def analyze_input():
    user_input = entry.get()
    if not user_input:
        lbl_result.config(text="Lütfen bir kelime girin!", fg="orange")
        return
    if is_valid_identifier(user_input):
        lbl_result.config(text=f"Sonuç: '{user_input}'\nGeçerli bir değişken ismidir", fg="green")
    else:
        lbl_result.config(text=f"Sonuç: '{user_input}'\nGeçerli bir değişken ismi değildir", fg="red")

root = tk.Tk()
root.title("Lexical Analyzer")
root.geometry("350x250") 
root.eval('tk::PlaceWindow . center')
lbl_title = tk.Label(root, text="Değişken Adı Kontrolcüsü", font=("Arial", 14, "bold"))
lbl_title.pack(pady=15)
entry = tk.Entry(root, font=("Arial", 12), width=25, justify="center")
entry.pack(pady=5)
btn_check = tk.Button(root, text="Analiz Et", font=("Arial", 12, "bold"), bg="#4CAF50", fg="white", command=analyze_input)
btn_check.pack(pady=15)
lbl_result = tk.Label(root, text="Sonuç burada görünecek...", font=("Arial", 11))
lbl_result.pack(pady=10)
root.bind('<Return>', lambda event: analyze_input())
root.mainloop()