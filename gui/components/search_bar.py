import tkinter as tk
from tkinter import ttk
from gui.theme import CARD_BG, FG_COLOR, ACCENT_CYAN, FONT_NORMAL

class SearchBar(tk.Frame):

    def __init__(self, parent, treeview, *args, **kwargs):
        super().__init__(parent, *args, bg=CARD_BG, **kwargs)
        self.treeview = treeview
        self.all_data = []
        tk.Label(self, text='Search:', bg=CARD_BG, fg=ACCENT_CYAN, font=FONT_NORMAL).pack(side='left', padx=(0, 10))
        self.entry = ttk.Entry(self, font=FONT_NORMAL, width=30)
        self.entry.pack(side='left', ipady=3)
        self.entry.insert(0, 'Search...')
        self.entry.bind('<FocusIn>', self.on_focus_in)
        self.entry.bind('<FocusOut>', self.on_focus_out)
        self.entry.bind('<KeyRelease>', self.filter_treeview)

    def on_focus_in(self, event):
        if self.entry.get() == 'Search...':
            self.entry.delete(0, tk.END)
            self.entry.config(foreground=FG_COLOR)

    def on_focus_out(self, event):
        if self.entry.get() == '':
            self.entry.insert(0, 'Search...')
            self.entry.config(foreground='gray')

    def set_data(self, data):
        self.all_data = data
        self.populate_tree(self.all_data)

    def populate_tree(self, data):
        for item in self.treeview.get_children():
            self.treeview.delete(item)
        for row in data:
            self.treeview.insert('', 'end', values=row)

    def filter_treeview(self, event):
        query = self.entry.get().lower()
        if query == 'search...' or query == '':
            self.populate_tree(self.all_data)
            return
        filtered = []
        for row in self.all_data:
            if any((query in str(cell).lower() for cell in row)):
                filtered.append(row)
        self.populate_tree(filtered)
