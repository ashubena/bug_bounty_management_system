from tkinter import ttk
BG_COLOR = '#12121c'
CARD_BG = '#1a1a2e'
PRIMARY_COLOR = '#7a00ff'
ACCENT_CYAN = '#00c8ff'
SUCCESS_GREEN = '#00ff9f'
DANGER_RED = '#ff3b3b'
FG_COLOR = '#ffffff'
BUTTON_BG = '#7a00ff'
BUTTON_HOVER = '#9633ff'
BUTTON_FG = '#ffffff'
SIDEBAR_BG = '#1a1a2e'
FONT_TITLE = ('Segoe UI', 20, 'bold')
FONT_SUBTITLE = ('Segoe UI', 16, 'bold')
FONT_NORMAL = ('Segoe UI', 10)
FONT_BOLD = ('Segoe UI', 10, 'bold')
FONT_NUMBER = ('Segoe UI', 28, 'bold')

def apply_theme(root):
    root.configure(bg=BG_COLOR)
    style = ttk.Style()
    style.theme_use('clam')
    style.configure('Treeview', background=CARD_BG, foreground=FG_COLOR, rowheight=28, fieldbackground=CARD_BG, font=FONT_NORMAL, borderwidth=0)
    style.map('Treeview', background=[('selected', ACCENT_CYAN)], foreground=[('selected', BG_COLOR)])
    style.configure('Treeview.Heading', background=PRIMARY_COLOR, foreground=FG_COLOR, font=FONT_BOLD, borderwidth=0, relief='flat')
    style.map('Treeview.Heading', background=[('active', BUTTON_HOVER)])
    style.configure('TButton', background=CARD_BG, foreground=FG_COLOR, font=FONT_BOLD, padding=8, borderwidth=1, bordercolor=PRIMARY_COLOR, relief='flat')
    style.map('TButton', background=[('active', BUTTON_HOVER)], foreground=[('active', FG_COLOR)])
    style.configure('Accent.TButton', background=PRIMARY_COLOR, foreground=FG_COLOR, borderwidth=0)
    style.map('Accent.TButton', background=[('active', BUTTON_HOVER)], foreground=[('active', FG_COLOR)])
    style.configure('Danger.TButton', background=DANGER_RED, foreground=FG_COLOR, borderwidth=0)
    style.map('Danger.TButton', background=[('active', '#ff5c5c')])
    style.configure('TEntry', fieldbackground=CARD_BG, foreground=FG_COLOR, insertcolor=ACCENT_CYAN, borderwidth=1, lightcolor=PRIMARY_COLOR, padding=5)
    style.configure('TCombobox', fieldbackground=CARD_BG, background=CARD_BG, foreground=FG_COLOR, borderwidth=1)
