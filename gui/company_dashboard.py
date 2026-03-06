import tkinter as tk
from gui.dashboard import BaseDashboard
from gui.program_management import ProgramManagement
from gui.submission_management import SubmissionManagement

class CompanyDashboard(BaseDashboard):

    def __init__(self, parent, controller):
        super().__init__(parent, controller, role_title='Company Portal')
        self.add_sidebar_btn('Manage Programs', self.show_programs)
        self.add_sidebar_btn('Review Submissions', self.show_submissions)
        self.show_programs()

    def show_programs(self):
        self.clear_content()
        self.set_content_title('PROGRAM MANAGEMENT')
        pm = ProgramManagement(self.content_area, user_role='Company', user_id=self.user['user_id'])
        pm.pack(fill='both', expand=True)

    def show_submissions(self):
        self.clear_content()
        self.set_content_title('SUBMISSION REVIEW')
        sm = SubmissionManagement(self.content_area, user_role='Company', user_id=self.user['user_id'])
        sm.pack(fill='both', expand=True)
