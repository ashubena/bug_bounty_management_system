import tkinter as tk
from tkinter import ttk, messagebox
import db
from datetime import datetime
from gui.theme import CARD_BG, FG_COLOR, PRIMARY_COLOR, ACCENT_CYAN, BG_COLOR, FONT_NORMAL
from gui.components.search_bar import SearchBar

class SubmissionManagement(tk.Frame):

    def __init__(self, parent, user_role, user_id=None):
        super().__init__(parent, bg=BG_COLOR)
        self.user_role = user_role
        self.user_id = user_id
        self.hacker_id = None
        self.company_id = None
        if self.user_role == 'Hacker':
            h_data = db.get_hacker_by_user_id(self.user_id)
            self.hacker_id = h_data['hacker_id'] if h_data else None
        elif self.user_role == 'Company':
            c_data = db.get_company_by_user_id(self.user_id)
            self.company_id = c_data['company_id'] if c_data else None
        self.create_widgets()
        self.load_data()

    def create_widgets(self):
        controls_frame = tk.Frame(self, bg=BG_COLOR)
        controls_frame.pack(fill='x', pady=(0, 15))
        btn_frame = tk.Frame(controls_frame, bg=BG_COLOR)
        btn_frame.pack(side='left')
        if self.user_role == 'Hacker':
            ttk.Button(btn_frame, text='SUBMIT VULNERABILITY', style='Accent.TButton', command=self.open_form).pack(side='left', padx=(0, 10))
            ttk.Button(btn_frame, text='EDIT SUBMISSION', command=self.edit_selected).pack(side='left', padx=10)
            ttk.Button(btn_frame, text='DELETE', style='Danger.TButton', command=self.delete_selected).pack(side='left', padx=10)
        elif self.user_role == 'Company':
            ttk.Button(btn_frame, text='REVIEW SELECTED', style='Accent.TButton', command=self.review_selected).pack(side='left', padx=(0, 10))
        elif self.user_role == 'Admin':
            ttk.Button(btn_frame, text='DELETE', style='Danger.TButton', command=self.delete_selected).pack(side='left', padx=10)
        ttk.Button(btn_frame, text='REFRESH', command=self.load_data).pack(side='left', padx=10)
        self.search_bar = SearchBar(controls_frame, None)
        self.search_bar.pack(side='right')
        cols = ('ID', 'Program', 'Type', 'Severity', 'Status', 'Date')
        self.tree = ttk.Treeview(self, columns=cols, show='headings')
        self.search_bar.treeview = self.tree
        self.tree.heading('ID', text='ID', anchor='center')
        self.tree.column('ID', anchor='center', width=80)
        self.tree.heading('Program', text='Program', anchor='center')
        self.tree.column('Program', anchor='center', width=250)
        self.tree.heading('Type', text='Type', anchor='center')
        self.tree.column('Type', anchor='center', width=150)
        self.tree.heading('Severity', text='Severity', anchor='center')
        self.tree.column('Severity', anchor='center', width=100)
        self.tree.heading('Status', text='Status', anchor='center')
        self.tree.column('Status', anchor='center', width=100)
        self.tree.heading('Date', text='Date', anchor='center')
        self.tree.column('Date', anchor='center', width=120)
        self.tree.pack(fill='both', expand=True)

    def load_data(self):
        data = []
        if self.user_role == 'Hacker' and self.hacker_id:
            subs = db._fetch_query('\n                SELECT s.submission_id, p.title, s.vulnerability_type, s.severity, s.status, s.submission_date \n                FROM Submissions s JOIN Programs p ON s.program_id = p.program_id \n                WHERE s.hacker_id = :1\n            ', (self.hacker_id,))
        elif self.user_role == 'Company' and self.company_id:
            subs = db._fetch_query('\n                SELECT s.submission_id, p.title, s.vulnerability_type, s.severity, s.status, s.submission_date \n                FROM Submissions s JOIN Programs p ON s.program_id = p.program_id \n                WHERE p.company_id = :1\n            ', (self.company_id,))
        else:
            subs = db._fetch_query('\n                SELECT s.submission_id, p.title, s.vulnerability_type, s.severity, s.status, s.submission_date \n                FROM Submissions s JOIN Programs p ON s.program_id = p.program_id\n            ')
        if subs:
            for s in subs:
                data.append((s['submission_id'], s['title'], s['vulnerability_type'], s['severity'], s['status'], s['submission_date']))
        self.search_bar.set_data(data)

    def open_form(self, submission=None):
        if submission and submission['status'] != 'Pending':
            messagebox.showwarning('Warning', 'Cannot edit processed submissions.')
            return
        form_win = tk.Toplevel(self)
        form_win.title('Vulnerability Submission')
        form_win.geometry('450x550')
        form_win.configure(bg=CARD_BG)
        content = tk.Frame(form_win, bg=CARD_BG)
        content.pack(fill='both', expand=True, padx=20, pady=20)
        tk.Label(content, text='Program:', bg=CARD_BG, fg=FG_COLOR).pack(anchor='w', padx=15, pady=(8, 0))
        programs = db.get_all_programs()
        prog_options = [f"{p['program_id']} - {p['title']}" for p in programs]
        prog_combo = ttk.Combobox(content, values=prog_options, state='readonly')
        prog_combo.pack(fill='x', padx=15, pady=5)
        tk.Label(content, text='Vulnerability Type:', bg=CARD_BG, fg=FG_COLOR).pack(anchor='w', padx=15, pady=(8, 0))
        VULN_TYPES = ['XSS', 'SQLi', 'CSRF', 'RCE', 'IDOR', 'SSRF', 'XXE', 'Auth Bypass', 'Info Disclosure', 'Other']
        type_combo = ttk.Combobox(content, values=VULN_TYPES, state='readonly')
        type_combo.pack(fill='x', padx=15, pady=5)
        tk.Label(content, text='Severity:', bg=CARD_BG, fg=FG_COLOR).pack(anchor='w', padx=15, pady=(8, 0))
        sev_combo = ttk.Combobox(content, values=['Low', 'Medium', 'High', 'Critical'], state='readonly')
        sev_combo.pack(fill='x', padx=15, pady=5)
        sev_combo.set('Medium')
        tk.Label(content, text='Description:', bg=CARD_BG, fg=FG_COLOR).pack(anchor='w', padx=15, pady=(8, 0))
        desc_text = tk.Text(content, height=5, bg=BG_COLOR, fg=FG_COLOR, insertbackground=ACCENT_CYAN, borderwidth=1, relief='solid')
        desc_text.pack(fill='x', padx=15, pady=5)
        if submission:
            for opt in prog_options:
                if opt.startswith(f"{submission['program_id']} - "):
                    prog_combo.set(opt)
                    break
            prog_combo.config(state='disabled')
            type_combo.set(submission['vulnerability_type'])
            sev_combo.set(submission['severity'])
            desc_text.insert('1.0', submission['description'])

        def save():
            prog_selection = prog_combo.get()
            v_type = type_combo.get()
            sev = sev_combo.get()
            desc = desc_text.get('1.0', tk.END).strip()
            if not prog_selection or not v_type:
                messagebox.showwarning('Validation Error', 'Program and Vulnerability Type are required.')
                return
            try:
                p_id_int = int(prog_selection.split(' - ', 1)[0])
            except (ValueError, IndexError):
                messagebox.showerror('Validation Error', 'Invalid program selection.')
                return
            if submission:
                ok = db._execute_query('\n                    UPDATE Submissions SET vulnerability_type=:1, severity=:2, description=:3\n                    WHERE submission_id=:4\n                ', (v_type, sev, desc, submission['submission_id']))
                if not ok:
                    messagebox.showerror('Database Error', 'Could not update submission. Check the terminal for details.')
                    return
                messagebox.showinfo('Success', 'Submission updated.')
            else:
                sub_date = datetime.now().date()
                new_id = db.create_submission(p_id_int, self.hacker_id, v_type, sev, desc, sub_date)
                if not new_id:
                    messagebox.showerror('Database Error', 'Could not submit. Check that Program ID exists.')
                    return
                messagebox.showinfo('Success', f'Vulnerability submitted (ID: {new_id}).')
            form_win.destroy()
            self.load_data()
        ttk.Button(content, text='SUBMIT', style='Accent.TButton', command=save).pack(pady=20, fill='x', padx=15, ipady=5)

    def edit_selected(self):
        selected = self.tree.selection()
        if not selected:
            return
        sub_id = self.tree.item(selected[0])['values'][0]
        sub = db._fetch_query('SELECT * FROM Submissions WHERE submission_id=:1', (sub_id,))
        if sub:
            self.open_form(sub[0])

    def delete_selected(self):
        selected = self.tree.selection()
        if not selected:
            return
        sub_id = self.tree.item(selected[0])['values'][0]
        if messagebox.askyesno('Confirm', 'Delete this submission?'):
            db.delete_submission(sub_id)
            self.load_data()

    def review_selected(self):
        selected = self.tree.selection()
        if not selected:
            return
        sub_id = self.tree.item(selected[0])['values'][0]
        rev_win = tk.Toplevel(self)
        rev_win.title('Review Submission')
        rev_win.geometry('350x250')
        rev_win.configure(bg=CARD_BG)
        content = tk.Frame(rev_win, bg=CARD_BG)
        content.pack(fill='both', expand=True, padx=20, pady=20)
        tk.Label(content, text='Update Status:', bg=CARD_BG, fg=FG_COLOR).pack(pady=(10, 10))
        status_combo = ttk.Combobox(content, values=['Pending', 'Approved', 'Rejected'], state='readonly')
        status_combo.pack(fill='x', padx=15, pady=5)
        sub = db._fetch_query('SELECT status FROM Submissions WHERE submission_id=:1', (sub_id,))
        if sub:
            status_combo.set(sub[0]['status'])

        def save():
            new_status = status_combo.get()
            db.update_submission_status(sub_id, new_status)
            messagebox.showinfo('Success', f'Status updated to {new_status}')
            rev_win.destroy()
            self.load_data()
        ttk.Button(content, text='SAVE REVIEW', style='Accent.TButton', command=save).pack(pady=20, fill='x', padx=15, ipady=5)
