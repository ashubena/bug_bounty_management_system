import tkinter as tk
from tkinter import ttk, messagebox
import db
from gui.theme import BG_COLOR, FG_COLOR, PRIMARY_COLOR, CARD_BG, ACCENT_CYAN, FONT_TITLE, FONT_NORMAL

class LoginScreen(tk.Frame):

    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG_COLOR)
        self.controller = controller
        self.create_widgets()

    def create_widgets(self):
        center_frame = tk.Frame(self, bg=CARD_BG, padx=50, pady=50, highlightbackground=PRIMARY_COLOR, highlightthickness=1)
        center_frame.place(relx=0.5, rely=0.5, anchor='center')
        self.title_lbl = tk.Label(center_frame, text='NEXUS SECURE LOGIN', font=FONT_TITLE, bg=CARD_BG, fg=FG_COLOR)
        self.title_lbl.pack(pady=(0, 30))
        tk.Label(center_frame, text='Email Address', bg=CARD_BG, fg=ACCENT_CYAN, font=FONT_NORMAL).pack(anchor='w')
        self.email_entry = ttk.Entry(center_frame, width=35, font=FONT_NORMAL)
        self.email_entry.pack(pady=(5, 15), ipady=3)
        self.email_entry.insert(0, 'admin@bugbounty.com')
        tk.Label(center_frame, text='Password', bg=CARD_BG, fg=ACCENT_CYAN, font=FONT_NORMAL).pack(anchor='w')
        self.pass_entry = ttk.Entry(center_frame, width=35, show='*', font=FONT_NORMAL)
        self.pass_entry.pack(pady=(5, 20), ipady=3)
        self.pass_entry.insert(0, 'admin123')
        login_btn = ttk.Button(center_frame, text='LOGIN', style='Accent.TButton', command=self.attempt_login)
        login_btn.pack(pady=(10, 0), fill='x', ipady=5)

    def attempt_login(self):
        email = self.email_entry.get().strip()
        password = self.pass_entry.get().strip()
        if not email or not password:
            messagebox.showerror('Access Denied', 'Credentials cannot be empty.')
            return
        user = db.get_user_by_email(email)
        if user and user['password'] == password:
            self.controller.login_success(user)
        else:
            messagebox.showerror('Access Denied', 'Invalid email or password.')
