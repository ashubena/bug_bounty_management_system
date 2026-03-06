import tkinter as tk
from tkinter import ttk
import db
from gui.dashboard import BaseDashboard
from gui.submission_management import SubmissionManagement
from gui.reward_management import RewardManagement
from gui.components.search_bar import SearchBar
from gui.theme import BG_COLOR, FONT_NORMAL

class HackerDashboard(BaseDashboard):

    def __init__(self, parent, controller):
        super().__init__(parent, controller, role_title='Hacker Portal')
        self.add_sidebar_btn('Active Programs', self.show_programs)
        self.add_sidebar_btn('My Submissions', self.show_submissions)
        self.add_sidebar_btn('My Rewards', self.show_rewards)
        self.show_programs()

    def show_programs(self):
        self.clear_content()
        self.set_content_title('ACTIVE BUG BOUNTY PROGRAMS')
        controls_frame = tk.Frame(self.content_area, bg=BG_COLOR)
        controls_frame.pack(fill='x', pady=(0, 15))
        search_bar = SearchBar(controls_frame, None)
        search_bar.pack(side='right')
        cols = ('ID', 'Company', 'Title', 'Reward Range', 'Ends On')
        tree = ttk.Treeview(self.content_area, columns=cols, show='headings')
        search_bar.treeview = tree
        tree.heading('ID', text='ID', anchor='center')
        tree.column('ID', anchor='center', width=80)
        tree.heading('Company', text='Company', anchor='center')
        tree.column('Company', anchor='center', width=150)
        tree.heading('Title', text='Title', anchor='center')
        tree.column('Title', anchor='center', width=250)
        tree.heading('Reward Range', text='Reward Range', anchor='center')
        tree.column('Reward Range', anchor='center', width=150)
        tree.heading('Ends On', text='Ends On', anchor='center')
        tree.column('Ends On', anchor='center', width=120)
        query = '\n            SELECT p.program_id, c.company_name, p.title, p.reward_range, p.end_date \n            FROM Programs p JOIN Companies c ON p.company_id = c.company_id\n        '
        progs = db._fetch_query(query)
        data = []
        if progs:
            for p in progs:
                data.append((p['program_id'], p['company_name'], p['title'], p['reward_range'], p['end_date']))
        search_bar.set_data(data)
        tree.pack(fill='both', expand=True)

    def show_submissions(self):
        self.clear_content()
        self.set_content_title('MY SUBMISSIONS TRACKER')
        sm = SubmissionManagement(self.content_area, user_role='Hacker', user_id=self.user['user_id'])
        sm.pack(fill='both', expand=True)

    def show_rewards(self):
        self.clear_content()
        self.set_content_title('MY REWARDS')
        rm = RewardManagement(self.content_area, user_role='Hacker', user_id=self.user['user_id'])
        rm.pack(fill='both', expand=True)
