"""
Многофункциональный калькулятор с темами оформления и режимами:
- Обычный
- Научный
- Программистский
"""

import tkinter as tk
from tkinter import ttk, messagebox
import math

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Многофункциональный калькулятор")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        
        # Переменные
        self.current_theme = "light"
        self.current_mode = "standard"
        self.expression = ""
        self.result_var = tk.StringVar()
        self.memory = 0
        
        # Настройка стилей
        self.setup_styles()
        
        # Создание интерфейса
        self.create_widgets()
        
        # Применение начальной темы
        self.apply_theme()
        
    def setup_styles(self):
        """Настройка стилей ttk"""
        self.style = ttk.Style()
        
        # Светлая тема
        self.style.theme_create("light_theme", parent="alt", settings={
            "TButton": {"configure": {"padding": 10, "font": ("Arial", 12)}},
            "TLabel": {"configure": {"font": ("Arial", 14)}},
            "TFrame": {"configure": {"background": "#f0f0f0"}}
        })
        
        # Темная тема
        self.style.theme_create("dark_theme", parent="alt", settings={
            "TButton": {"configure": {"padding": 10, "font": ("Arial", 12), 
                                     "background": "#333333", "foreground": "white"}},
            "TLabel": {"configure": {"font": ("Arial", 14), 
                                    "background": "#2d2d2d", "foreground": "white"}},
            "TFrame": {"configure": {"background": "#2d2d2d"}}
        })
        
    def create_widgets(self):
        """Создание виджетов интерфейса"""
        # Меню
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # Меню выбора темы
        theme_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Тема", menu=theme_menu)
        theme_menu.add_command(label="Светлая", command=lambda: self.change_theme("light"))
        theme_menu.add_command(label="Темная", command=lambda: self.change_theme("dark"))
        theme_menu.add_command(label="Синяя", command=lambda: self.change_theme("blue"))
        theme_menu.add_command(label="Зеленая", command=lambda: self.change_theme("green"))
        
        # Меню выбора режима
        mode_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Режим", menu=mode_menu)
        mode_menu.add_command(label="Обычный", command=lambda: self.change_mode("standard"))
        mode_menu.add_command(label="Научный", command=lambda: self.change_mode("scientific"))
        mode_menu.add_command(label="Программист", command=lambda: self.change_mode("programmer"))
        
        # Меню памяти
        memory_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Память", menu=memory_menu)
        memory_menu.add_command(label="Сохранить (MS)", command=self.memory_store)
        memory_menu.add_command(label="Очистить (MC)", command=self.memory_clear)
        memory_menu.add_command(label="Вспомнить (MR)", command=self.memory_recall)
        memory_menu.add_command(label="Добавить (M+)", command=self.memory_add)
        
        # Основной фрейм
        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Дисплей
        self.display_frame = tk.Frame(self.main_frame)
        self.display_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.expression_label = tk.Label(self.display_frame, text="", 
                                        font=("Arial", 10), anchor="e", height=1)
        self.expression_label.pack(fill=tk.X)
        
        self.result_display = tk.Entry(self.display_frame, textvariable=self.result_var,
                                      font=("Arial", 20), justify="right", 
                                      state="readonly", readonlybackground="white")
        self.result_display.pack(fill=tk.X, ipady=10)
        
        # Область кнопок
        self.buttons_frame = tk.Frame(self.main_frame)
        self.buttons_frame.pack(fill=tk.BOTH, expand=True)
        
        # Переменная для хранения кнопок
        self.buttons = {}
        
        # Изначально показываем обычный режим
        self.show_standard_buttons()
        
    def clear_buttons(self):
        """Очистка всех кнопок"""
        for widget in self.buttons_frame.winfo_children():
            widget.destroy()
        self.buttons = {}
        
    def show_standard_buttons(self):
        """Показать кнопки обычного режима"""
        self.clear_buttons()
        
        buttons = [
            ['7', '8', '9', '/', 'C'],
            ['4', '5', '6', '*', 'CE'],
            ['1', '2', '3', '-', '√'],
            ['0', '.', '=', '+', '±']
        ]
        
        self.create_button_grid(buttons)
        
    def show_scientific_buttons(self):
        """Показать кнопки научного режима"""
        self.clear_buttons()
        
        buttons = [
            ['sin', 'cos', 'tan', 'log', 'ln'],
            ['7', '8', '9', '/', 'C'],
            ['4', '5', '6', '*', 'CE'],
            ['1', '2', '3', '-', '√'],
            ['0', '.', '=', '+', '±'],
            ['(', ')', 'π', 'e', 'x²'],
            ['asin', 'acos', 'atan', '10^x', 'n!']
        ]
        
        self.create_button_grid(buttons)
        
    def show_programmer_buttons(self):
        """Показать кнопки режима программиста"""
        self.clear_buttons()
        
        buttons = [
            ['HEX', 'DEC', 'OCT', 'BIN', 'C'],
            ['A', 'B', 'C', 'D', 'E'],
            ['F', '7', '8', '9', '/'],
            ['4', '5', '6', '*', 'CE'],
            ['1', '2', '3', '-', 'AND'],
            ['0', '.', '=', '+', 'OR'],
            ['<<', '>>', 'XOR', 'NOT', 'MOD']
        ]
        
        self.create_button_grid(buttons)
        
    def create_button_grid(self, button_list):
        """Создание сетки кнопок"""
        for i, row in enumerate(button_list):
            self.buttons_frame.grid_rowconfigure(i, weight=1)
            for j, text in enumerate(row):
                self.buttons_frame.grid_columnconfigure(j, weight=1)
                btn = tk.Button(self.buttons_frame, text=text, font=("Arial", 12),
                               command=lambda t=text: self.on_button_click(t))
                btn.grid(row=i, column=j, sticky="nsew", padx=2, pady=2)
                self.buttons[text] = btn
                
    def on_button_click(self, text):
        """Обработка нажатия кнопки"""
        current = self.result_var.get()
        
        if text in '0123456789.':
            self.expression += text
            self.update_display()
            
        elif text in '+-*/':
            self.expression += text
            self.update_display()
            
        elif text == '=':
            self.calculate()
            
        elif text == 'C':
            self.clear_all()
            
        elif text == 'CE':
            self.clear_entry()
            
        elif text == '√':
            self.expression = f"sqrt({self.expression})"
            self.calculate()
            
        elif text == '±':
            if self.expression:
                if self.expression.startswith('-'):
                    self.expression = self.expression[1:]
                else:
                    self.expression = '-' + self.expression
                self.update_display()
                
        elif text == 'π':
            self.expression += str(math.pi)
            self.update_display()
            
        elif text == 'e':
            self.expression += str(math.e)
            self.update_display()
            
        elif text == 'x²':
            self.expression = f"({self.expression})**2"
            self.calculate()
            
        elif text in ['sin', 'cos', 'tan', 'asin', 'acos', 'atan']:
            self.expression = f"{text}({self.expression})"
            self.calculate()
            
        elif text == 'log':
            self.expression = f"log10({self.expression})"
            self.calculate()
            
        elif text == 'ln':
            self.expression = f"log({self.expression})"
            self.calculate()
            
        elif text == '10^x':
            self.expression = f"10**({self.expression})"
            self.calculate()
            
        elif text == 'n!':
            self.expression = f"factorial({self.expression})"
            self.calculate()
            
        elif text == 'AND':
            self.expression += ' & '
            self.update_display()
            
        elif text == 'OR':
            self.expression += ' | '
            self.update_display()
            
        elif text == 'XOR':
            self.expression += ' ^ '
            self.update_display()
            
        elif text == 'NOT':
            self.expression = f"~({self.expression})"
            self.calculate()
            
        elif text == '<<':
            self.expression += ' << '
            self.update_display()
            
        elif text == '>>':
            self.expression += ' >> '
            self.update_display()
            
        elif text == 'MOD':
            self.expression += ' % '
            self.update_display()
            
        elif text in ['HEX', 'DEC', 'OCT', 'BIN']:
            self.convert_number(text)
            
    def calculate(self):
        """Вычисление выражения"""
        try:
            # Безопасное вычисление (ограниченный eval)
            result = eval(self.expression, {
                "__builtins__": None,
                "sqrt": math.sqrt,
                "sin": math.sin,
                "cos": math.cos,
                "tan": math.tan,
                "asin": math.asin,
                "acos": math.acos,
                "atan": math.atan,
                "log10": math.log10,
                "log": math.log,
                "pi": math.pi,
                "e": math.e,
                "factorial": math.factorial,
                "abs": abs,
                "round": round
            })
            
            if isinstance(result, float):
                if result.is_integer():
                    result = int(result)
                else:
                    result = round(result, 10)
                    
            self.expression = str(result)
            self.update_display()
            
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка вычисления: {str(e)}")
            self.clear_all()
            
    def convert_number(self, mode):
        """Конвертация чисел между системами счисления"""
        try:
            current = self.expression.strip()
            if not current:
                return
                
            # Определяем текущую систему счисления
            if all(c in '01' for c in current):
                value = int(current, 2)
            elif all(c in '01234567' for c in current):
                value = int(current, 8)
            elif all(c in '0123456789' for c in current):
                value = int(current)
            elif all(c in '0123456789ABCDEFabcdef' for c in current):
                value = int(current, 16)
            else:
                messagebox.showerror("Ошибка", "Неверный формат числа")
                return
                
            # Конвертируем в выбранную систему
            if mode == 'HEX':
                self.expression = hex(value)[2:].upper()
            elif mode == 'DEC':
                self.expression = str(value)
            elif mode == 'OCT':
                self.expression = oct(value)[2:]
            elif mode == 'BIN':
                self.expression = bin(value)[2:]
                
            self.update_display()
            
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка конвертации: {str(e)}")
            
    def update_display(self):
        """Обновление дисплея"""
        self.result_var.set(self.expression)
        
    def clear_all(self):
        """Полная очистка"""
        self.expression = ""
        self.update_display()
        
    def clear_entry(self):
        """Очистка текущего ввода"""
        self.expression = ""
        self.update_display()
        
    def memory_store(self):
        """Сохранить в память"""
        try:
            self.memory = float(self.expression) if self.expression else 0
            messagebox.showinfo("Память", f"Сохранено: {self.memory}")
        except:
            messagebox.showerror("Ошибка", "Неверное число")
            
    def memory_clear(self):
        """Очистить память"""
        self.memory = 0
        messagebox.showinfo("Память", "Память очищена")
        
    def memory_recall(self):
        """Вспомнить из памяти"""
        self.expression = str(self.memory)
        self.update_display()
        
    def memory_add(self):
        """Добавить к памяти"""
        try:
            current = float(self.expression) if self.expression else 0
            self.memory += current
            messagebox.showinfo("Память", f"Память: {self.memory}")
        except:
            messagebox.showerror("Ошибка", "Неверное число")
            
    def change_theme(self, theme):
        """Изменение темы оформления"""
        self.current_theme = theme
        self.apply_theme()
        
    def apply_theme(self):
        """Применение темы оформления"""
        if self.current_theme == "light":
            bg_color = "#f0f0f0"
            fg_color = "black"
            btn_bg = "white"
            display_bg = "white"
            
        elif self.current_theme == "dark":
            bg_color = "#2d2d2d"
            fg_color = "white"
            btn_bg = "#333333"
            display_bg = "#404040"
            
        elif self.current_theme == "blue":
            bg_color = "#e3f2fd"
            fg_color = "#0d47a1"
            btn_bg = "#1976d2"
            display_bg = "#ffffff"
            
        elif self.current_theme == "green":
            bg_color = "#e8f5e9"
            fg_color = "#1b5e20"
            btn_bg = "#388e3c"
            display_bg = "#ffffff"
            
        # Применение цветов
        self.root.configure(bg=bg_color)
        self.main_frame.configure(bg=bg_color)
        self.display_frame.configure(bg=bg_color)
        self.buttons_frame.configure(bg=bg_color)
        
        self.expression_label.configure(bg=bg_color, fg=fg_color)
        self.result_display.configure(readonlybackground=display_bg, fg=fg_color)
        
        for btn in self.buttons.values():
            if self.current_theme in ["light", "blue", "green"]:
                btn.configure(bg=btn_bg, fg="white" if self.current_theme != "light" else "black")
            else:
                btn.configure(bg=btn_bg, fg="white")
                
    def change_mode(self, mode):
        """Изменение режима калькулятора"""
        self.current_mode = mode
        self.clear_all()
        
        if mode == "standard":
            self.root.geometry("400x600")
            self.show_standard_buttons()
        elif mode == "scientific":
            self.root.geometry("450x700")
            self.show_scientific_buttons()
        elif mode == "programmer":
            self.root.geometry("450x650")
            self.show_programmer_buttons()

def main():
    """Главная функция"""
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()
