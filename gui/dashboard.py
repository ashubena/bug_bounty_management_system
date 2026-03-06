import tkinter as tk
from tkinter import ttk
from gui.theme import BG_COLOR, CARD_BG, PRIMARY_COLOR, ACCENT_CYAN, SIDEBAR_BG, FG_COLOR, FONT_SUBTITLE, FONT_NORMAL, FONT_BOLD, FONT_TITLE, FONT_NUMBER

class BaseDashboard(tk.Frame):

    def __init__(self, parent, controller, role_title='Dashboard'):
        super().__init__(parent, bg=BG_COLOR)
        self.controller = controller
        self.role_title = role_title
        self.user = self.controller.current_user
        self.create_layout()

    def create_layout(self):
        top_bar_container = tk.Frame(self, bg=PRIMARY_COLOR, height=62)
        top_bar_container.pack(side='top', fill='x')
        top_bar = tk.Frame(top_bar_container, bg=CARD_BG, height=60)
        top_bar.pack(side='top', fill='x', pady=(0, 2))
        top_bar.pack_propagate(False)
        title_lbl = tk.Label(top_bar, text=f'NEXUS // {self.role_title.upper()}', font=FONT_SUBTITLE, bg=CARD_BG, fg=FG_COLOR)
        title_lbl.pack(side='left', padx=25, pady=15)
        user_lbl = tk.Label(top_bar, text=f"USER: {self.user['name']}  |  ROLE: {self.user['role']}", font=FONT_NORMAL, bg=CARD_BG, fg=ACCENT_CYAN)
        user_lbl.pack(side='right', padx=25, pady=15)
        main_container = tk.Frame(self, bg=BG_COLOR)
        main_container.pack(fill='both', expand=True)
        self.sidebar = tk.Frame(main_container, bg=SIDEBAR_BG, width=250)
        self.sidebar.pack(side='left', fill='y')
        self.sidebar.pack_propagate(False)
        tk.Label(self.sidebar, text='NAVIGATION', font=FONT_BOLD, bg=SIDEBAR_BG, fg=PRIMARY_COLOR).pack(anchor='w', padx=25, pady=(25, 10))
        self.content_area = tk.Frame(main_container, bg=BG_COLOR, padx=30, pady=30)
        self.content_area.pack(side='right', fill='both', expand=True)
        logout_btn = ttk.Button(self.sidebar, text='LOGOUT', style='Danger.TButton', command=self.confirm_logout)
        logout_btn.pack(side='bottom', fill='x', pady=25, padx=25)

    def confirm_logout(self):
        conf_win = tk.Toplevel(self)
        conf_win.title('Confirm Logout')
        conf_win.geometry('350x150')
        conf_win.configure(bg=CARD_BG)
        conf_win.attributes('-topmost', True)
        tk.Label(conf_win, text='Are you sure you want to terminate your session?', bg=CARD_BG, fg=FG_COLOR, font=FONT_NORMAL, wraplength=300).pack(pady=20)
        btn_frame = tk.Frame(conf_win, bg=CARD_BG)
        btn_frame.pack(pady=10)
        ttk.Button(btn_frame, text='Yes', style='Accent.TButton', command=lambda: [conf_win.destroy(), self.controller.show_login()]).pack(side='left', padx=10)
        ttk.Button(btn_frame, text='Cancel', command=conf_win.destroy).pack(side='left', padx=10)

    def add_sidebar_btn(self, text, command):
        btn = ttk.Button(self.sidebar, text=text, command=command)
        btn.pack(side='top', fill='x', pady=8, padx=25)

    def clear_content(self):
        for widget in self.content_area.winfo_children():
            widget.destroy()

    def set_content_title(self, title):
        tk.Label(self.content_area, text=title, font=FONT_SUBTITLE, bg=BG_COLOR, fg=ACCENT_CYAN).pack(anchor='w', pady=(0, 20))
