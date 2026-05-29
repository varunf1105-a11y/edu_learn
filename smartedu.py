# ==========================================================
# SMART EDU - FINAL CLEAN INDUSTRY READY VERSION
# ==========================================================

import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox, filedialog, colorchooser
import mysql.connector
import random
import subprocess
import tempfile
import threading
import time
import webview

import matplotlib.pyplot as plt
from PIL import ImageGrab

# ==========================================================
# APP CONFIG
# ==========================================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

APP_BG = "#0F172A"
SIDEBAR = "#111827"
CARD = "#1E293B"
ACCENT = "#3B82F6"

app = ctk.CTk()
app.geometry("1500x850")
app.title("SmartEdu - AI Powered Learning Platform")
app.configure(fg_color=APP_BG)

# ==========================================================
# DATABASE CONNECTION
# ==========================================================

try:

    conn = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="YOUR_PASSWORD",
    )

    cur = conn.cursor()

    cur.execute("""
    CREATE DATABASE IF NOT EXISTS smrtedu
    """)

    cur.execute("USE smrtedu")

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INT AUTO_INCREMENT PRIMARY KEY,
        username VARCHAR(255) UNIQUE,
        role VARCHAR(50)
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS students(
        student_id VARCHAR(50) PRIMARY KEY,
        name VARCHAR(100),
        attendance INT,
        marks INT
    )
    """)

    cur.execute("""
    INSERT IGNORE INTO students
    VALUES('101','Varun',85,90)
    """)

    conn.commit()

except Exception as e:
    messagebox.showerror("Database Error", str(e))

# ==========================================================
# GLOBALS
# ==========================================================

generated_otp = None
current_user = None
current_role = None
tabs = None

# ==========================================================
# MAIN LAYOUT
# ==========================================================

sidebar = ctk.CTkFrame(
    app,
    width=250,
    fg_color=SIDEBAR,
    corner_radius=0
)

content = ctk.CTkFrame(
    app,
    fg_color=APP_BG
)

# ==========================================================
# LOGIN SCREEN
# ==========================================================

login_frame = ctk.CTkFrame(
    app,
    fg_color=APP_BG
)

login_frame.pack(fill="both", expand=True)

# LEFT PANEL

left = ctk.CTkFrame(
    login_frame,
    fg_color="#111827",
    corner_radius=0
)

left.pack(side="left", fill="both", expand=True)

ctk.CTkLabel(
    left,
    text="SMART EDU",
    font=("Arial", 42, "bold"),
    text_color="white"
).place(relx=0.5, rely=0.4, anchor="center")

ctk.CTkLabel(
    left,
    text="AI Powered Learning Platform",
    font=("Arial", 18),
    text_color="#94A3B8"
).place(relx=0.5, rely=0.47, anchor="center")

# RIGHT PANEL

right = ctk.CTkFrame(
    login_frame,
    fg_color=APP_BG
)

right.pack(side="right", fill="both", expand=True)

login_card = ctk.CTkFrame(
    right,
    width=420,
    height=520,
    fg_color=CARD,
    corner_radius=25
)

login_card.place(relx=0.5, rely=0.5, anchor="center")

ctk.CTkLabel(
    login_card,
    text="Welcome Back 👋",
    font=("Arial", 30, "bold")
).pack(pady=(40, 10))

ctk.CTkLabel(
    login_card,
    text="Login to continue",
    text_color="#94A3B8",
    font=("Arial", 15)
).pack(pady=(0, 30))

username_entry = ctk.CTkEntry(
    login_card,
    placeholder_text="Username",
    width=320,
    height=50,
    corner_radius=15
)

username_entry.pack(pady=15)

role_menu = ctk.CTkOptionMenu(
    login_card,
    values=["Student", "Teacher"],
    width=320,
    height=50,
    corner_radius=15
)

role_menu.pack(pady=15)

otp_entry = ctk.CTkEntry(
    login_card,
    placeholder_text="Enter OTP",
    width=320,
    height=50,
    corner_radius=15
)

otp_entry.pack(pady=15)

# ==========================================================
# OTP
# ==========================================================

def generate_otp():

    global generated_otp

    generated_otp = random.randint(1000, 9999)

    messagebox.showinfo(
        "OTP Verification",
        f"Your OTP is: {generated_otp}"
    )

# ==========================================================
# SIDEBAR
# ==========================================================

def build_sidebar():

    for widget in sidebar.winfo_children():
        widget.destroy()

    ctk.CTkLabel(
        sidebar,
        text="SMART EDU",
        font=("Arial", 28, "bold")
    ).pack(pady=40)

    menu_items = [
        "🏠 Dashboard",
        "📝 Notes",
        "💻 Coding Lab",
        "📊 Analytics",
        "🌐 LMS"
    ]

    for item in menu_items:

        ctk.CTkButton(
            sidebar,
            text=item,
            height=50,
            corner_radius=12,
            anchor="w",
            fg_color="transparent",
            hover_color="#1E293B",
            font=("Arial", 16)
        ).pack(fill="x", padx=20, pady=8)

    ctk.CTkButton(
        sidebar,
        text="Exit",
        command=app.destroy,
        fg_color="#EF4444",
        hover_color="#DC2626",
        height=50
    ).pack(side="bottom", padx=20, pady=30, fill="x")

# ==========================================================
# DASHBOARD
# ==========================================================

def build_dashboard():

    dashboard = ctk.CTkFrame(
        content,
        fg_color=APP_BG
    )

    dashboard.pack(fill="x", padx=20, pady=20)

    header = ctk.CTkFrame(
        dashboard,
        fg_color=APP_BG
    )

    header.pack(fill="x")

    ctk.CTkLabel(
        header,
        text=f"Welcome, {current_user} 👋",
        font=("Arial", 30, "bold")
    ).pack(side="left")

    ctk.CTkLabel(
        header,
        text=current_role,
        fg_color=ACCENT,
        corner_radius=10,
        width=100,
        height=35
    ).pack(side="right")

    cards_frame = ctk.CTkFrame(
        dashboard,
        fg_color=APP_BG
    )

    cards_frame.pack(fill="x", pady=20)

    card_data = [
        ("👨‍🎓 Students", "120"),
        ("📚 Courses", "15"),
        ("📊 Attendance", "89%"),
        ("💻 Coding Labs", "8")
    ]

    for title, value in card_data:

        card = ctk.CTkFrame(
            cards_frame,
            width=250,
            height=140,
            fg_color=CARD,
            corner_radius=20
        )

        card.pack(side="left", padx=10)

        ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 20)
        ).place(relx=0.08, rely=0.25)

        ctk.CTkLabel(
            card,
            text=value,
            font=("Arial", 35, "bold"),
            text_color=ACCENT
        ).place(relx=0.08, rely=0.55)

# ==========================================================
# NOTES TAB
# ==========================================================

def create_notes():

    import tkinter as tk
    from tkinter import filedialog, messagebox, colorchooser
    from PIL import ImageGrab

    tab = tabs.tab("Notes")

    for widget in tab.winfo_children():
        widget.destroy()

    # ==========================================================
    # MAIN MENU SCREEN
    # ==========================================================

    main_frame = ctk.CTkFrame(
        tab,
        fg_color="#1E1E1E"
    )

    main_frame.pack(fill="both", expand=True)

    ctk.CTkLabel(
        main_frame,
        text="SMART NOTES",
        font=("Arial", 40, "bold")
    ).pack(pady=(80, 20))

    ctk.CTkLabel(
        main_frame,
        text="Choose Workspace",
        font=("Arial", 20)
    ).pack(pady=(0, 50))

    button_frame = ctk.CTkFrame(
        main_frame,
        fg_color="transparent"
    )

    button_frame.pack()

    # ==========================================================
    # TEXT NOTES WINDOW
    # ==========================================================

    def open_text_notes():

        win = ctk.CTkToplevel(app)
        win.title("Text Notes")
        win.geometry("1400x900")

        win.attributes("-fullscreen", True)

        # ======================================================
        # TOP BAR
        # ======================================================

        topbar = ctk.CTkFrame(
            win,
            height=60,
            fg_color="#252526"
        )

        topbar.pack(fill="x")

        ctk.CTkLabel(
            topbar,
            text="📝 TEXT NOTES",
            font=("Arial", 24, "bold")
        ).pack(side="left", padx=20)

        # ======================================================
        # TEXT AREA
        # ======================================================

        text_frame = ctk.CTkFrame(
            win,
            fg_color="#1E1E1E"
        )

        text_frame.pack(fill="both", expand=True)

        text_area = tk.Text(
            text_frame,
            bg="#1E1E1E",
            fg="white",
            insertbackground="white",
            font=("Segoe UI", 16),
            wrap="word",
            padx=30,
            pady=30,
            relief="flat"
        )

        scrollbar = tk.Scrollbar(
            text_frame,
            command=text_area.yview
        )

        text_area.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(side="right", fill="y")
        text_area.pack(fill="both", expand=True)

        # ======================================================
        # FUNCTIONS
        # ======================================================

        def save_notes():

            file_path = filedialog.asksaveasfilename(
                defaultextension=".txt",
                filetypes=[
                    ("Text Files", "*.txt")
                ]
            )

            if file_path:

                with open(
                    file_path,
                    "w",
                    encoding="utf-8"
                ) as file:

                    file.write(
                        text_area.get("1.0", tk.END)
                    )

                messagebox.showinfo(
                    "Saved",
                    "Notes Saved Successfully"
                )

        def open_notes():

            file_path = filedialog.askopenfilename(
                filetypes=[
                    ("Text Files", "*.txt")
                ]
            )

            if file_path:

                with open(
                    file_path,
                    "r",
                    encoding="utf-8"
                ) as file:

                    text_area.delete("1.0", tk.END)

                    text_area.insert(
                        tk.END,
                        file.read()
                    )

        # ======================================================
        # BUTTONS
        # ======================================================

        ctk.CTkButton(
            topbar,
            text="📂 Open",
            command=open_notes,
            width=120
        ).pack(side="left", padx=10)

        ctk.CTkButton(
            topbar,
            text="💾 Save",
            command=save_notes,
            width=120
        ).pack(side="left", padx=10)

        ctk.CTkButton(
            topbar,
            text="❌ Exit",
            width=120,
            fg_color="#DC2626",
            hover_color="#B91C1C",
            command=win.destroy
        ).pack(side="right", padx=20)

    # ==========================================================
    # DRAWING WINDOW
    # ==========================================================

    def open_drawing_board():

        win = ctk.CTkToplevel(app)

        win.title("Drawing Board")

        win.geometry("1500x950")

        win.attributes("-fullscreen", True)

        current_tool = "pen"
        current_color = "black"

        brush_size = tk.IntVar(value=3)

        history = []

        # ======================================================
        # TOOLBAR
        # ======================================================

        toolbar = ctk.CTkFrame(
            win,
            height=70,
            fg_color="#252526"
        )

        toolbar.pack(fill="x")

        # ======================================================
        # CANVAS
        # ======================================================

        canvas = tk.Canvas(
            win,
            bg="white",
            cursor="cross",
            highlightthickness=0
        )

        canvas.pack(fill="both", expand=True)

        last_x = None
        last_y = None

        start_x = None
        start_y = None

        # ======================================================
        # DRAW FUNCTIONS
        # ======================================================

        def start_draw(event):

            nonlocal last_x, last_y
            nonlocal start_x, start_y

            last_x = event.x
            last_y = event.y

            start_x = event.x
            start_y = event.y

        def draw(event):

            nonlocal last_x, last_y

            color = current_color

            if current_tool == "eraser":
                color = "white"

            if current_tool in ["pen", "eraser"]:

                item = canvas.create_line(
                    last_x,
                    last_y,
                    event.x,
                    event.y,
                    fill=color,
                    width=brush_size.get(),
                    smooth=True,
                    capstyle=tk.ROUND
                )

                history.append(item)

                last_x = event.x
                last_y = event.y

        def stop_draw(event):

            if current_tool == "rectangle":

                item = canvas.create_rectangle(
                    start_x,
                    start_y,
                    event.x,
                    event.y,
                    outline=current_color,
                    width=brush_size.get()
                )

                history.append(item)

            elif current_tool == "oval":

                item = canvas.create_oval(
                    start_x,
                    start_y,
                    event.x,
                    event.y,
                    outline=current_color,
                    width=brush_size.get()
                )

                history.append(item)

            elif current_tool == "line":

                item = canvas.create_line(
                    start_x,
                    start_y,
                    event.x,
                    event.y,
                    fill=current_color,
                    width=brush_size.get()
                )

                history.append(item)

        canvas.bind("<Button-1>", start_draw)
        canvas.bind("<B1-Motion>", draw)
        canvas.bind("<ButtonRelease-1>", stop_draw)

        # ======================================================
        # TOOLS
        # ======================================================

        def set_tool(tool):

            nonlocal current_tool
            current_tool = tool

        def choose_color():

            nonlocal current_color

            color = colorchooser.askcolor()[1]

            if color:
                current_color = color

        def clear_canvas():

            canvas.delete("all")
            history.clear()

        def undo():

            if history:

                canvas.delete(history[-1])

                history.pop()

        def save_drawing():

            file_path = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[
                    ("PNG Files", "*.png")
                ]
            )

            if not file_path:
                return

            x = canvas.winfo_rootx()
            y = canvas.winfo_rooty()

            w = x + canvas.winfo_width()
            h = y + canvas.winfo_height()

            ImageGrab.grab().crop(
                (x, y, w, h)
            ).save(file_path)

            messagebox.showinfo(
                "Saved",
                "Drawing Saved Successfully"
            )

        # ======================================================
        # BUTTONS
        # ======================================================

        tools = [
            ("✏ Pen", "pen"),
            ("🩹 Eraser", "eraser"),
            ("⬛ Rectangle", "rectangle"),
            ("⚪ Oval", "oval"),
            ("📏 Line", "line")
        ]

        for text, tool in tools:

            ctk.CTkButton(
                toolbar,
                text=text,
                width=110,
                command=lambda t=tool: set_tool(t)
            ).pack(side="left", padx=5, pady=10)

        ctk.CTkButton(
            toolbar,
            text="🎨 Color",
            command=choose_color,
            width=100
        ).pack(side="left", padx=5)

        ctk.CTkLabel(
            toolbar,
            text="Brush"
        ).pack(side="left", padx=(15, 5))

        ctk.CTkSlider(
            toolbar,
            from_=1,
            to=30,
            variable=brush_size,
            width=150
        ).pack(side="left")

        ctk.CTkButton(
            toolbar,
            text="↩ Undo",
            command=undo,
            width=90
        ).pack(side="right", padx=5)

        ctk.CTkButton(
            toolbar,
            text="🗑 Clear",
            command=clear_canvas,
            width=90,
            fg_color="#DC2626",
            hover_color="#B91C1C"
        ).pack(side="right", padx=5)

        ctk.CTkButton(
            toolbar,
            text="💾 Save",
            command=save_drawing,
            width=100
        ).pack(side="right", padx=5)

        ctk.CTkButton(
            toolbar,
            text="❌ Exit",
            command=win.destroy,
            width=100,
            fg_color="#DC2626",
            hover_color="#B91C1C"
        ).pack(side="right", padx=20)

    # ==========================================================
    # MAIN BUTTONS
    # ==========================================================

    ctk.CTkButton(
        button_frame,
        text="📝 TEXT NOTES",
        width=300,
        height=150,
        font=("Arial", 24, "bold"),
        command=open_text_notes
    ).pack(side="left", padx=40)

    ctk.CTkButton(
        button_frame,
        text="🎨 DRAWING BOARD",
        width=300,
        height=150,
        font=("Arial", 24, "bold"),
        fg_color="#2563EB",
        hover_color="#1D4ED8",
        command=open_drawing_board
    ).pack(side="left", padx=40)

# ==========================================================
# CODING TAB
# ==========================================================

def create_coding():

    import threading
    import tempfile
    import subprocess
    import os

    tab = tabs.tab("Coding")

    for widget in tab.winfo_children():
        widget.destroy()

    # ==========================================================
    # MAIN CONTAINER
    # ==========================================================

    main_frame = ctk.CTkFrame(tab, fg_color="#1E1E1E")
    main_frame.pack(fill="both", expand=True)

    # ==========================================================
    # TOP TOOLBAR
    # ==========================================================

    top_frame = ctk.CTkFrame(
        main_frame,
        height=50,
        fg_color="#252526"
    )

    top_frame.pack(fill="x")

    # ==========================================================
    # LANGUAGE SELECTOR
    # ==========================================================

    language_menu = ctk.CTkOptionMenu(
        top_frame,
        values=["Python", "C", "Java"],
        width=140
    )

    language_menu.set("Python")
    language_menu.pack(side="left", padx=10, pady=10)

    # ==========================================================
    # PANED WINDOW (EDITOR + TERMINAL)
    # ==========================================================

    paned = tk.PanedWindow(
        main_frame,
        orient=tk.VERTICAL,
        sashwidth=5,
        bg="#1E1E1E"
    )

    paned.pack(fill="both", expand=True)

    # ==========================================================
    # CODE EDITOR FRAME
    # ==========================================================

    editor_frame = tk.Frame(
        paned,
        bg="#1E1E1E"
    )

    # ==========================================================
    # CODE EDITOR
    # ==========================================================

    code_editor = tk.Text(
        editor_frame,
        bg="#1E1E1E",
        fg="white",
        insertbackground="white",
        font=("Consolas", 14),
        undo=True,
        wrap="none",
        padx=15,
        pady=15,
        relief="flat"
    )

    editor_scroll_y = tk.Scrollbar(
        editor_frame,
        command=code_editor.yview
    )

    editor_scroll_x = tk.Scrollbar(
        editor_frame,
        orient="horizontal",
        command=code_editor.xview
    )

    code_editor.configure(
        yscrollcommand=editor_scroll_y.set,
        xscrollcommand=editor_scroll_x.set
    )

    editor_scroll_y.pack(side="right", fill="y")
    editor_scroll_x.pack(side="bottom", fill="x")

    code_editor.pack(fill="both", expand=True)

    # ==========================================================
    # TERMINAL FRAME
    # ==========================================================

    terminal_frame = tk.Frame(
        paned,
        bg="#111111",
        height=200
    )

    terminal_header = tk.Label(
        terminal_frame,
        text="TERMINAL",
        bg="#202020",
        fg="white",
        anchor="w",
        padx=10,
        font=("Arial", 11, "bold")
    )

    terminal_header.pack(fill="x")

    # ==========================================================
    # OUTPUT BOX
    # ==========================================================

    output_box = tk.Text(
        terminal_frame,
        bg="black",
        fg="#00FF66",
        insertbackground="white",
        font=("Consolas", 12),
        wrap="word",
        relief="flat"
    )

    output_scroll = tk.Scrollbar(
        terminal_frame,
        command=output_box.yview
    )

    output_box.configure(
        yscrollcommand=output_scroll.set
    )

    output_scroll.pack(side="right", fill="y")
    output_box.pack(fill="both", expand=True)

    # ==========================================================
    # ADD PANELS
    # ==========================================================

    paned.add(editor_frame, stretch="always")
    paned.add(terminal_frame)

    # ==========================================================
    # STATUS BAR
    # ==========================================================

    status_bar = tk.Label(
        main_frame,
        text="Ready",
        anchor="w",
        bg="#007ACC",
        fg="white",
        padx=10
    )

    status_bar.pack(fill="x")

    # ==========================================================
    # TERMINAL HELPERS
    # ==========================================================

    def write_output(text):

        output_box.insert(tk.END, text)
        output_box.see(tk.END)

    def clear_terminal():

        output_box.delete("1.0", tk.END)

    # ==========================================================
    # RUN CODE
    # ==========================================================

    def execute_code():

        language = language_menu.get()

        code = code_editor.get("1.0", tk.END)

        clear_terminal()

        status_bar.config(text="Running...")

        try:

            # ==================================================
            # PYTHON
            # ==================================================

            if language == "Python":

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".py",
                    mode="w"
                ) as file:

                    file.write(code)
                    temp_path = file.name

                result = subprocess.run(
                    ["python3", temp_path],
                    capture_output=True,
                    text=True
                )

                write_output(result.stdout)
                write_output(result.stderr)

                os.remove(temp_path)

            # ==================================================
            # C
            # ==================================================

            elif language == "C":

                c_file = "temp.c"

                with open(c_file, "w") as file:
                    file.write(code)

                compile_process = subprocess.run(
                    ["gcc", c_file, "-o", "temp"],
                    capture_output=True,
                    text=True
                )

                if compile_process.stderr:

                    write_output(compile_process.stderr)

                else:

                    run_process = subprocess.run(
                        ["./temp"],
                        capture_output=True,
                        text=True
                    )

                    write_output(run_process.stdout)
                    write_output(run_process.stderr)

            # ==================================================
            # JAVA
            # ==================================================

            elif language == "Java":

                java_file = "Main.java"

                with open(java_file, "w") as file:
                    file.write(code)

                compile_process = subprocess.run(
                    ["javac", java_file],
                    capture_output=True,
                    text=True
                )

                if compile_process.stderr:

                    write_output(compile_process.stderr)

                else:

                    run_process = subprocess.run(
                        ["java", "Main"],
                        capture_output=True,
                        text=True
                    )

                    write_output(run_process.stdout)
                    write_output(run_process.stderr)

            status_bar.config(text="Execution Finished")

        except Exception as e:

            write_output(f"\nSYSTEM ERROR:\n{str(e)}")
            status_bar.config(text="Error")

    # ==========================================================
    # THREADING
    # ==========================================================

    def run_code():

        thread = threading.Thread(
            target=execute_code
        )

        thread.daemon = True
        thread.start()

    # ==========================================================
    # SAVE CODE
    # ==========================================================

    def save_code():

        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[
                ("Python Files", "*.py"),
                ("C Files", "*.c"),
                ("Java Files", "*.java"),
                ("All Files", "*.*")
            ]
        )

        if file_path:

            with open(file_path, "w") as file:

                file.write(
                    code_editor.get("1.0", tk.END)
                )

            messagebox.showinfo(
                "Saved",
                "Code Saved Successfully"
            )

    # ==========================================================
    # BUTTONS
    # ==========================================================

    run_btn = ctk.CTkButton(
        top_frame,
        text="▶ Run",
        command=run_code,
        fg_color="#16A34A",
        hover_color="#15803D",
        width=100
    )

    run_btn.pack(side="left", padx=5)

    save_btn = ctk.CTkButton(
        top_frame,
        text="💾 Save",
        command=save_code,
        width=100
    )

    save_btn.pack(side="left", padx=5)

    clear_btn = ctk.CTkButton(
        top_frame,
        text="🗑 Clear",
        command=clear_terminal,
        fg_color="#DC2626",
        hover_color="#B91C1C",
        width=100
    )

    clear_btn.pack(side="left", padx=5)

    # ==========================================================
    # DEFAULT CODE
    # ==========================================================

    code_editor.insert(
        "1.0",
        '''print("Welcome to SmartEdu IDE")'''
    )

# ==========================================================
# PERFORMANCE TAB
# ==========================================================

def create_performance():

    tab = tabs.tab("Performance")

    for widget in tab.winfo_children():
        widget.destroy()

    def graph():

        subjects = ["Python", "Java", "C"]
        marks = [90, 85, 80]

        plt.figure(figsize=(5, 4))

        plt.bar(subjects, marks)

        plt.title("Student Performance")

        plt.xlabel("Subjects")
        plt.ylabel("Marks")

        plt.show()

    ctk.CTkButton(
        tab,
        text="Show Performance Graph",
        command=graph
    ).pack(pady=30)

# ==========================================================
# LMS TAB
# ==========================================================

def create_lms():

    tab = tabs.tab("LMS")

    for widget in tab.winfo_children():
        widget.destroy()

    ctk.CTkLabel(
        tab,
        text="Secure LMS Mode",
        font=("Arial", 25, "bold")
    ).pack(pady=20)

    def open_secure_lms():

        webview.create_window(
            title="GU LMS Secure Mode",
            url="https://gulms.galgotiasuniversity.org",
            fullscreen=True
        )

        webview.start()

    ctk.CTkButton(
        tab,
        text="Open Secure LMS",
        command=open_secure_lms,
        width=250,
        height=50
    ).pack(pady=30)

# ==========================================================
# TEACHER TAB
# ==========================================================

def create_teacher():

    if current_role != "Teacher":
        return

    tab = tabs.tab("Teacher")

    for widget in tab.winfo_children():
        widget.destroy()

    box = tk.Text(
        tab,
        font=("Arial", 14)
    )

    box.pack(fill="both", expand=True, padx=20, pady=20)

    def load_students():

        box.delete("1.0", tk.END)

        cur.execute("SELECT * FROM students")

        data = cur.fetchall()

        for row in data:

            box.insert(
                tk.END,
                str(row) + "\n"
            )

    ctk.CTkButton(
        tab,
        text="Load Students",
        command=load_students
    ).pack(pady=10)

# ==========================================================
# BUILD TABS
# ==========================================================

def build_tabs():

    global tabs

    tabs = ctk.CTkTabview(content)
    tabs.pack(expand=True, fill="both", padx=20, pady=10)

    tabs.add("Notes")
    tabs.add("Coding")
    tabs.add("Performance")
    tabs.add("LMS")

    if current_role == "Teacher":
        tabs.add("Teacher")

    create_notes()
    create_coding()
    create_performance()
    create_lms()
    create_teacher()

# ==========================================================
# ANIMATION
# ==========================================================

def animate_login():

    login_btn.configure(text="Logging in...")

    for i in range(101):

        login_btn.configure(
            text=f"Loading {i}%"
        )

        app.update()

        time.sleep(0.01)

    login_frame.pack_forget()

    sidebar.pack(side="left", fill="y")

    content.pack(
        side="right",
        expand=True,
        fill="both"
    )

    build_sidebar()
    build_dashboard()
    build_tabs()

# ==========================================================
# LOGIN
# ==========================================================

def login():

    global current_user
    global current_role

    username = username_entry.get()
    otp = otp_entry.get()
    role = role_menu.get()

    if username == "":

        messagebox.showerror(
            "Error",
            "Please enter username"
        )

        return

    if generated_otp is None:

        messagebox.showerror(
            "Error",
            "Generate OTP First"
        )

        return

    if otp != str(generated_otp):

        messagebox.showerror(
            "Error",
            "Invalid OTP"
        )

        return

    current_user = username
    current_role = role

    try:

        cur.execute(
            """
            INSERT INTO users(username, role)
            VALUES(%s,%s)
            """,
            (username, role)
        )

        conn.commit()

    except:
        pass

    threading.Thread(
        target=animate_login
    ).start()

# ==========================================================
# LOGIN BUTTONS
# ==========================================================

otp_btn = ctk.CTkButton(
    login_card,
    text="Generate OTP",
    width=320,
    height=50,
    corner_radius=15,
    fg_color="#2563EB",
    command=generate_otp
)

otp_btn.pack(pady=(25, 15))

login_btn = ctk.CTkButton(
    login_card,
    text="Login",
    width=320,
    height=50,
    corner_radius=15,
    fg_color="#10B981",
    hover_color="#059669",
    font=("Arial", 18, "bold"),
    command=login
)

login_btn.pack(pady=10)

ctk.CTkLabel(
    login_card,
    text="SmartEdu v2.0 • Industry Ready Project",
    text_color="#64748B"
).pack(side="bottom", pady=20)

# ==========================================================
# RUN APP
# ==========================================================

app.mainloop()

# ==========================================================
# CLOSE DB
# ==========================================================

try:
    conn.close()
except:
    pass