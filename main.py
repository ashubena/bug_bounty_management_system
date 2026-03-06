import tkinter as tk
from gui.theme import apply_theme
from gui.login import LoginScreen
from gui.admin_dashboard import AdminDashboard
from gui.company_dashboard import CompanyDashboard
from gui.hacker_dashboard import HackerDashboard

class BugBountyApp:

    def __init__(self, root):
        self.root = root
        self.root.title('Bug Bounty Program Management System')
        self.root.geometry('1200x800')
        apply_theme(self.root)
        self.current_user = None
        self.current_frame = None
        self.show_login()

    def switch_frame(self, frame_class, *args, **kwargs):
        if self.current_frame is not None:
            self.current_frame.destroy()
        self.current_frame = frame_class(self.root, self, *args, **kwargs)
        self.current_frame.pack(fill='both', expand=True)

    def show_login(self):
        self.current_user = None
        self.switch_frame(LoginScreen)

    def login_success(self, user):
        self.current_user = user
        role = user.get('role')
        if role == 'Admin':
            self.switch_frame(AdminDashboard)
        elif role == 'Company':
            self.switch_frame(CompanyDashboard)
        elif role == 'Hacker':
            self.switch_frame(HackerDashboard)
if __name__ == '__main__':
    root = tk.Tk()
    app = BugBountyApp(root)
    root.mainloop()
