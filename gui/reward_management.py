import tkinter as tk
from tkinter import ttk, messagebox
import db
from datetime import datetime
from gui.theme import CARD_BG, FG_COLOR, ACCENT_CYAN, BG_COLOR, FONT_NORMAL
from gui.components.search_bar import SearchBar

class RewardManagement(tk.Frame):

    def __init__(self, parent, user_role, user_id=None):
        super().__init__(parent, bg=BG_COLOR)
        self.user_role = user_role
        self.user_id = user_id
        self.hacker_id = None
        if self.user_role == 'Hacker':
            h_data = db.get_hacker_by_user_id(self.user_id)
            self.hacker_id = h_data['hacker_id'] if h_data else None
        self.create_widgets()
        self.load_data()

    def create_widgets(self):
        controls_frame = tk.Frame(self, bg=BG_COLOR)
        controls_frame.pack(fill='x', pady=(0, 15))
        btn_frame = tk.Frame(controls_frame, bg=BG_COLOR)
        btn_frame.pack(side='left')
        if self.user_role == 'Admin':
            ttk.Button(btn_frame, text='ISSUE REWARD', style='Accent.TButton', command=self.open_form).pack(side='left', padx=(0, 10))
            ttk.Button(btn_frame, text='UPDATE STATUS', command=self.update_status).pack(side='left', padx=10)
        ttk.Button(btn_frame, text='REFRESH', command=self.load_data).pack(side='left', padx=10)
        self.search_bar = SearchBar(controls_frame, None)
        self.search_bar.pack(side='right')
        cols = ('ID', 'Submission ID', 'Amount', 'Status', 'Payment Date')
        if self.user_role == 'Hacker':
            cols = ('ID', 'Program', 'Vulnerability', 'Amount', 'Status', 'Date')
        self.tree = ttk.Treeview(self, columns=cols, show='headings')
        self.search_bar.treeview = self.tree
        self.tree.heading('ID', text='ID', anchor='center')
        self.tree.column('ID', anchor='center', width=80)
        if self.user_role == 'Admin':
            self.tree.heading('Submission ID', text='Submission ID', anchor='center')
            self.tree.column('Submission ID', anchor='center', width=120)
            self.tree.heading('Amount', text='Amount', anchor='center')
            self.tree.column('Amount', anchor='center', width=100)
            self.tree.heading('Status', text='Status', anchor='center')
            self.tree.column('Status', anchor='center', width=100)
            self.tree.heading('Payment Date', text='Payment Date', anchor='center')
            self.tree.column('Payment Date', anchor='center', width=120)
        else:
            self.tree.heading('Program', text='Program', anchor='center')
            self.tree.column('Program', anchor='center', width=200)
            self.tree.heading('Vulnerability', text='Vulnerability', anchor='center')
            self.tree.column('Vulnerability', anchor='center', width=150)
            self.tree.heading('Amount', text='Amount', anchor='center')
            self.tree.column('Amount', anchor='center', width=100)
            self.tree.heading('Status', text='Status', anchor='center')
            self.tree.column('Status', anchor='center', width=100)
            self.tree.heading('Date', text='Date', anchor='center')
            self.tree.column('Date', anchor='center', width=120)
        self.tree.pack(fill='both', expand=True)

    def load_data(self):
        data = []
        if self.user_role == 'Hacker' and self.hacker_id:
            query = '\n                SELECT r.reward_id, p.title, s.vulnerability_type, r.amount, r.payment_status, r.payment_date \n                FROM Rewards r \n                JOIN Submissions s ON r.submission_id = s.submission_id \n                JOIN Programs p ON s.program_id = p.program_id \n                WHERE s.hacker_id = :1\n            '
            rewards = db._fetch_query(query, (self.hacker_id,))
            if rewards:
                for r in rewards:
                    data.append((r['reward_id'], r['title'], r['vulnerability_type'], f"${r['amount']}", r['payment_status'], r['payment_date']))
        elif self.user_role == 'Admin':
            rewards = db._fetch_query('SELECT * FROM Rewards')
            if rewards:
                for r in rewards:
                    data.append((r['reward_id'], r['submission_id'], f"${r['amount']}", r['payment_status'], r['payment_date']))
        self.search_bar.set_data(data)

    def open_form(self):
        form_win = tk.Toplevel(self)
        form_win.title('Issue Reward')
        form_win.geometry('500x320')
        form_win.configure(bg=CARD_BG)
        content = tk.Frame(form_win, bg=CARD_BG)
        content.pack(fill='both', expand=True, padx=20, pady=20)
        tk.Label(content, text='Submission (Approved, no existing reward):', bg=CARD_BG, fg=FG_COLOR).pack(anchor='w', padx=15, pady=(8, 0))
        eligible = db._fetch_query("\n            SELECT s.submission_id, u.name AS hacker_name, s.vulnerability_type, s.severity\n            FROM Submissions s\n            JOIN Hackers h ON h.hacker_id = s.hacker_id\n            JOIN Users u   ON u.user_id   = h.user_id\n            WHERE s.status = 'Approved'\n              AND NOT EXISTS (SELECT 1 FROM Rewards r WHERE r.submission_id = s.submission_id)\n            ORDER BY s.submission_id\n        ")
        sub_options = [f"{s['submission_id']} - {s['hacker_name']} ({s['vulnerability_type']}, {s['severity']})" for s in eligible]
        sub_combo = ttk.Combobox(content, values=sub_options, state='readonly', width=60)
        sub_combo.pack(fill='x', padx=15, pady=5)
        if not sub_options:
            tk.Label(content, text='(no eligible submissions — approve one first)', bg=CARD_BG, fg='#ff6b6b').pack(anchor='w', padx=15)
        tk.Label(content, text='Amount ($):', bg=CARD_BG, fg=FG_COLOR).pack(anchor='w', padx=15, pady=(12, 0))
        amount_entry = ttk.Entry(content)
        amount_entry.pack(fill='x', padx=15, pady=5)

        def save():
            sub_selection = sub_combo.get()
            amt = amount_entry.get()
            if not sub_selection or not amt:
                messagebox.showwarning('Error', 'All fields required.')
                return
            try:
                sub_id = int(sub_selection.split(' - ', 1)[0])
                amt = float(amt)
            except (ValueError, IndexError):
                messagebox.showerror('Error', 'Invalid number format.')
                return
            success = db.create_reward(sub_id, amt)
            if success:
                messagebox.showinfo('Success', f'Reward issued (ID: {success}).')
                form_win.destroy()
                self.load_data()
            else:
                messagebox.showerror('Error', 'Could not issue reward. Ensure the submission is still Approved and unrewarded.')
        ttk.Button(content, text='ISSUE REWARD', style='Accent.TButton', command=save).pack(pady=20, fill='x', padx=15, ipady=5)

    def update_status(self):
        selected = self.tree.selection()
        if not selected:
            return
        reward_id = self.tree.item(selected[0])['values'][0]
        if messagebox.askyesno('Confirm', "Mark this reward as 'Paid'?"):
            pay_date = datetime.now().date()
            ok = db.update_payment_status(reward_id, 'Paid', pay_date)
            if not ok:
                messagebox.showerror('Database Error', 'Could not update payment. Check the terminal for details.')
                return
            self.load_data()
            messagebox.showinfo('Success', 'Payment status updated.')
