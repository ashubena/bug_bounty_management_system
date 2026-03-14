import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import db
from gui.theme import CARD_BG, FG_COLOR, PRIMARY_COLOR, ACCENT_CYAN, BG_COLOR, FONT_NORMAL
from gui.components.search_bar import SearchBar

class ProgramManagement(tk.Frame):

    def __init__(self, parent, user_role, user_id=None):
        super().__init__(parent, bg=BG_COLOR)
        self.user_role = user_role
        self.user_id = user_id
        if self.user_role == 'Company':
            comp_data = db.get_company_by_user_id(self.user_id)
            self.company_id = comp_data['company_id'] if comp_data else None
        else:
            self.company_id = None
        self.create_widgets()
        self.load_data()

    def create_widgets(self):
        controls_frame = tk.Frame(self, bg=BG_COLOR)
        controls_frame.pack(fill='x', pady=(0, 15))
        btn_frame = tk.Frame(controls_frame, bg=BG_COLOR)
        btn_frame.pack(side='left')
        if self.user_role == 'Company':
            ttk.Button(btn_frame, text='CREATE PROGRAM', style='Accent.TButton', command=self.open_form).pack(side='left', padx=(0, 10))
            ttk.Button(btn_frame, text='EDIT SELECTED', command=self.edit_selected).pack(side='left', padx=10)
            ttk.Button(btn_frame, text='DELETE SELECTED', style='Danger.TButton', command=self.delete_selected).pack(side='left', padx=10)
        ttk.Button(btn_frame, text='REFRESH', command=self.load_data).pack(side='left', padx=10)
        self.search_bar = SearchBar(controls_frame, None)
        self.search_bar.pack(side='right')
        cols = ('ID', 'Title', 'Reward Range', 'Start Date', 'End Date')
        if self.user_role == 'Admin':
            cols = ('ID', 'Company ID', 'Title', 'Reward Range', 'Start Date', 'End Date')
        self.tree = ttk.Treeview(self, columns=cols, show='headings')
        self.search_bar.treeview = self.tree
        self.tree.heading('ID', text='ID', anchor='center')
        self.tree.column('ID', anchor='center', width=80)
        if self.user_role == 'Admin':
            self.tree.heading('Company ID', text='Company ID', anchor='center')
            self.tree.column('Company ID', anchor='center', width=100)
        self.tree.heading('Title', text='Title', anchor='center')
        self.tree.column('Title', anchor='center', width=250)
        self.tree.heading('Reward Range', text='Reward Range', anchor='center')
        self.tree.column('Reward Range', anchor='center', width=150)
        self.tree.heading('Start Date', text='Start Date', anchor='center')
        self.tree.column('Start Date', anchor='center', width=120)
        self.tree.heading('End Date', text='End Date', anchor='center')
        self.tree.column('End Date', anchor='center', width=120)
        self.tree.pack(fill='both', expand=True)

    def load_data(self):
        data = []
        if self.user_role == 'Company' and self.company_id:
            programs = db.get_programs_by_company(self.company_id)
            for p in programs:
                data.append((p['program_id'], p['title'], p['reward_range'], p['start_date'], p['end_date']))
        elif self.user_role == 'Admin':
            programs = db.get_all_programs()
            for p in programs:
                data.append((p['program_id'], p['company_id'], p['title'], p['reward_range'], p['start_date'], p['end_date']))
        self.search_bar.set_data(data)

    def open_form(self, program=None):
        form_win = tk.Toplevel(self)
        form_win.title('Program Details')
        form_win.geometry('450x550')
        form_win.configure(bg=CARD_BG)
        content = tk.Frame(form_win, bg=CARD_BG)
        content.pack(fill='both', expand=True, padx=20, pady=20)
        tk.Label(content, text='Title:', bg=CARD_BG, fg=FG_COLOR).pack(anchor='w', padx=15, pady=(8, 0))
        title_entry = ttk.Entry(content)
        title_entry.pack(fill='x', padx=15, pady=5)
        tk.Label(content, text='Description:', bg=CARD_BG, fg=FG_COLOR).pack(anchor='w', padx=15, pady=(8, 0))
        desc_text = tk.Text(content, height=5, bg=BG_COLOR, fg=FG_COLOR, insertbackground=ACCENT_CYAN, borderwidth=1, relief='solid')
        desc_text.pack(fill='x', padx=15, pady=5)
        tk.Label(content, text='Reward Range:', bg=CARD_BG, fg=FG_COLOR).pack(anchor='w', padx=15, pady=(8, 0))
        reward_entry = ttk.Entry(content)
        reward_entry.pack(fill='x', padx=15, pady=5)
        tk.Label(content, text='Start Date (YYYY-MM-DD):', bg=CARD_BG, fg=FG_COLOR).pack(anchor='w', padx=15, pady=(8, 0))
        start_entry = ttk.Entry(content)
        start_entry.pack(fill='x', padx=15, pady=5)
        tk.Label(content, text='End Date (YYYY-MM-DD):', bg=CARD_BG, fg=FG_COLOR).pack(anchor='w', padx=15, pady=(8, 0))
        end_entry = ttk.Entry(content)
        end_entry.pack(fill='x', padx=15, pady=5)
        if program:
            title_entry.insert(0, program['title'])
            desc_text.insert('1.0', program['description'])
            reward_entry.insert(0, program['reward_range'])
            start_entry.insert(0, program['start_date'])
            end_entry.insert(0, program['end_date'])

        def save():
            t = title_entry.get()
            d = desc_text.get('1.0', tk.END).strip()
            r = reward_entry.get()
            s = start_entry.get()
            e = end_entry.get()
            if not t or not s or (not e):
                messagebox.showwarning('Validation Error', 'Title and Dates are required.')
                return
            try:
                s_date = datetime.strptime(s, '%Y-%m-%d').date()
                e_date = datetime.strptime(e, '%Y-%m-%d').date()
            except ValueError:
                messagebox.showerror('Validation Error', 'Dates must be in YYYY-MM-DD format (e.g. 2026-05-18).')
                return
            if program:
                ok = db.update_program(program['program_id'], t, d, r, s_date, e_date)
                if not ok:
                    messagebox.showerror('Database Error', 'Could not update program. Check the terminal for details.')
                    return
                messagebox.showinfo('Success', 'Program updated successfully.')
            else:
                new_id = db.create_program(self.company_id, t, d, r, s_date, e_date)
                if not new_id:
                    messagebox.showerror('Database Error', 'Could not create program. Check the terminal for details.')
                    return
                messagebox.showinfo('Success', f'Program created successfully (ID: {new_id}).')
            form_win.destroy()
            self.load_data()
        ttk.Button(content, text='SAVE PROGRAM', style='Accent.TButton', command=save).pack(pady=20, fill='x', padx=15, ipady=5)

    def edit_selected(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning('Warning', 'Please select a program to edit.')
            return
        item = self.tree.item(selected[0])
        prog_id = item['values'][0]
        prog = db._fetch_query('SELECT * FROM Programs WHERE program_id = :1', (prog_id,))
        if prog:
            self.open_form(prog[0])

    def delete_selected(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning('Warning', 'Please select a program to delete.')
            return
        if messagebox.askyesno('Confirm', 'Are you sure you want to delete this program? This will also delete related submissions.'):
            prog_id = self.tree.item(selected[0])['values'][0]
            db.delete_program(prog_id)
            self.load_data()
            messagebox.showinfo('Success', 'Program deleted.')
