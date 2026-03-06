import tkinter as tk
from tkinter import ttk
import db
from gui.dashboard import BaseDashboard
from gui.program_management import ProgramManagement
from gui.submission_management import SubmissionManagement
from gui.reward_management import RewardManagement
from gui.components.search_bar import SearchBar
from gui.theme import CARD_BG, FG_COLOR, SUCCESS_GREEN, DANGER_RED, FONT_NORMAL, BG_COLOR, FONT_SUBTITLE, FONT_NUMBER, PRIMARY_COLOR

class AdminDashboard(BaseDashboard):

    def __init__(self, parent, controller):
        super().__init__(parent, controller, role_title='Admin Control')
        self.add_sidebar_btn('System Reports', self.show_reports)
        self.add_sidebar_btn('Manage Users', self.show_users)
        self.add_sidebar_btn('Manage Programs', self.show_programs)
        self.add_sidebar_btn('View Submissions', self.show_submissions)
        self.add_sidebar_btn('Manage Rewards', self.show_rewards)
        self.show_reports()

    def show_reports(self):
        self.clear_content()
        self.set_content_title('SYSTEM DIAGNOSTICS & REPORTS')
        total_users = db._fetch_query('SELECT COUNT(*) as c FROM Users')[0]['c']
        total_progs = db._fetch_query('SELECT COUNT(*) as c FROM Programs')[0]['c']
        total_subs = db._fetch_query('SELECT COUNT(*) as c FROM Submissions')[0]['c']
        total_rewards_data = db._fetch_query("SELECT SUM(amount) as s FROM Rewards WHERE payment_status='Paid'")
        total_rewards = total_rewards_data[0]['s'] if total_rewards_data and total_rewards_data[0]['s'] else 0
        total_critical = db._fetch_query("SELECT COUNT(*) as c FROM Submissions WHERE severity='Critical'")[0]['c']
        metrics_frame = tk.Frame(self.content_area, bg=BG_COLOR)
        metrics_frame.pack(fill='x', pady=20)
        self.create_metric_card(metrics_frame, 'Total Users', str(total_users), 0, 0)
        self.create_metric_card(metrics_frame, 'Total Programs', str(total_progs), 0, 1)
        self.create_metric_card(metrics_frame, 'Total Submissions', str(total_subs), 0, 2)
        self.create_metric_card(metrics_frame, 'Rewards Disbursed', f'${total_rewards:,.2f}', 1, 0, color=SUCCESS_GREEN)
        self.create_metric_card(metrics_frame, 'Total Critical Bugs', str(total_critical), 1, 1, color=DANGER_RED, border_color=DANGER_RED)

    def create_metric_card(self, parent, title, value, row, col, color=FG_COLOR, border_color=PRIMARY_COLOR):
        card_border = tk.Frame(parent, bg=border_color, padx=1, pady=1)
        card_border.grid(row=row, column=col, padx=15, pady=15, sticky='nsew')
        card = tk.Frame(card_border, bg=CARD_BG, padx=25, pady=25, width=300, height=140)
        card.pack(fill='both', expand=True)
        card.pack_propagate(False)
        tk.Label(card, text=value, font=FONT_NUMBER, bg=CARD_BG, fg=color).pack(anchor='center', pady=(5, 0))
        tk.Label(card, text=title, font=FONT_NORMAL, bg=CARD_BG, fg=FG_COLOR).pack(anchor='center', pady=(10, 0))

    def show_users(self):
        self.clear_content()
        self.set_content_title('USER MANAGEMENT')
        controls_frame = tk.Frame(self.content_area, bg=BG_COLOR)
        controls_frame.pack(fill='x', pady=(0, 15))
        cols = ('ID', 'Name', 'Email', 'Role')
        search_bar = SearchBar(controls_frame, None)
        search_bar.pack(side='left')
        tree = ttk.Treeview(self.content_area, columns=cols, show='headings')
        search_bar.treeview = tree
        tree.heading('ID', text='ID', anchor='center')
        tree.column('ID', anchor='center', width=80)
        tree.heading('Name', text='Name', anchor='center')
        tree.column('Name', anchor='center', width=200)
        tree.heading('Email', text='Email', anchor='center')
        tree.column('Email', anchor='center', width=250)
        tree.heading('Role', text='Role', anchor='center')
        tree.column('Role', anchor='center', width=120)
        tree.pack(fill='both', expand=True)
        users = db._fetch_query('SELECT user_id, name, email, role FROM Users')
        data = []
        for u in users:
            data.append((u['user_id'], u['name'], u['email'], u['role']))
        search_bar.set_data(data)

    def show_programs(self):
        self.clear_content()
        self.set_content_title('ALL PROGRAMS MANAGEMENT')
        pm = ProgramManagement(self.content_area, user_role='Admin')
        pm.pack(fill='both', expand=True)

    def show_submissions(self):
        self.clear_content()
        self.set_content_title('ALL SUBMISSIONS')
        sm = SubmissionManagement(self.content_area, user_role='Admin')
        sm.pack(fill='both', expand=True)

    def show_rewards(self):
        self.clear_content()
        self.set_content_title('REWARD MANAGEMENT')
        rm = RewardManagement(self.content_area, user_role='Admin')
        rm.pack(fill='both', expand=True)
