import tkinter as tk
from tkinter import ttk, messagebox
from app import Resume, generate_pdf_with_progress


class ResumeGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Resume Builder")
        self.root.geometry("900x700")

        self.education = []
        self.experience = []
        self.projects = []
        self.achievements = []

        self.create_tabs()

    def create_tabs(self):
        self.tabs = ttk.Notebook(self.root)
        self.tabs.pack(fill="both", expand=True)

        self.tab_personal = ttk.Frame(self.tabs)
        self.tab_education = ttk.Frame(self.tabs)
        self.tab_experience = ttk.Frame(self.tabs)
        self.tab_projects = ttk.Frame(self.tabs)
        self.tab_achievements = ttk.Frame(self.tabs)
        self.tab_generate = ttk.Frame(self.tabs)

        self.tabs.add(self.tab_personal, text="Personal")
        self.tabs.add(self.tab_education, text="Education")
        self.tabs.add(self.tab_experience, text="Experience")
        self.tabs.add(self.tab_projects, text="Projects")
        self.tabs.add(self.tab_achievements, text="Achievements")
        self.tabs.add(self.tab_generate, text="Generate PDF")

        self.personal_tab()
        self.education_tab()
        self.experience_tab()
        self.projects_tab()
        self.achievements_tab()
        self.generate_tab()

    # ---------------- PERSONAL ----------------
    def personal_tab(self):
        ttk.Label(self.tab_personal, text="Name").pack()
        self.name_entry = ttk.Entry(self.tab_personal, width=40)
        self.name_entry.pack()

        ttk.Label(self.tab_personal, text="Email").pack()
        self.email_entry = ttk.Entry(self.tab_personal, width=40)
        self.email_entry.pack()

        ttk.Label(self.tab_personal, text="Mobile").pack()
        self.mobile_entry = ttk.Entry(self.tab_personal, width=40)
        self.mobile_entry.pack()

        ttk.Label(self.tab_personal, text="Skills (comma-separated)").pack()
        self.skills_entry = ttk.Entry(self.tab_personal, width=60)
        self.skills_entry.pack()

        ttk.Label(self.tab_personal, text="Other Activities").pack()
        self.activities_text = tk.Text(self.tab_personal, height=4)
        self.activities_text.pack(fill="x")

    # ---------------- EDUCATION ----------------
    def education_tab(self):
        self.edu_entries = {}
        for label in ["Level", "Institution", "Field", "Duration", "Score"]:
            ttk.Label(self.tab_education, text=label).pack()
            entry = ttk.Entry(self.tab_education)
            entry.pack()
            self.edu_entries[label.lower()] = entry

        ttk.Button(self.tab_education, text="Add Education", command=self.add_education).pack(pady=5)

    def add_education(self):
        self.education.append({
            "level": self.edu_entries["level"].get(),
            "institution": self.edu_entries["institution"].get(),
            "field": self.edu_entries["field"].get(),
            "duration": self.edu_entries["duration"].get(),
            "score": self.edu_entries["score"].get()
        })
        messagebox.showinfo("Added", "Education added successfully")

    # ---------------- EXPERIENCE ----------------
    def experience_tab(self):
        self.exp_entries = {}
        for label in ["Job Role", "Company", "Duration", "Location"]:
            ttk.Label(self.tab_experience, text=label).pack()
            entry = ttk.Entry(self.tab_experience)
            entry.pack()
            self.exp_entries[label.lower().replace(" ", "_")] = entry

        ttk.Label(self.tab_experience, text="Description (one bullet per line)").pack()
        self.exp_desc = tk.Text(self.tab_experience, height=5)
        self.exp_desc.pack(fill="x")

        ttk.Button(self.tab_experience, text="Add Experience", command=self.add_experience).pack(pady=5)

    def add_experience(self):
        self.experience.append({
            "job_role": self.exp_entries["job_role"].get(),
            "company_name": self.exp_entries["company"].get(),
            "description": self.exp_desc.get("1.0", "end").strip(),
            "duration": self.exp_entries["duration"].get(),
            "location": self.exp_entries["location"].get()
        })
        messagebox.showinfo("Added", "Experience added successfully")

    # ---------------- PROJECTS ----------------
    def projects_tab(self):
        ttk.Label(self.tab_projects, text="Project Name").pack()
        self.project_name = ttk.Entry(self.tab_projects)
        self.project_name.pack()

        ttk.Label(self.tab_projects, text="Description").pack()
        self.project_desc = tk.Text(self.tab_projects, height=4)
        self.project_desc.pack(fill="x")

        ttk.Button(self.tab_projects, text="Add Project", command=self.add_project).pack(pady=5)

    def add_project(self):
        self.projects.append({
            "name": self.project_name.get(),
            "description": self.project_desc.get("1.0", "end").strip()
        })
        messagebox.showinfo("Added", "Project added successfully")

    # ---------------- ACHIEVEMENTS ----------------
    def achievements_tab(self):
        ttk.Label(self.tab_achievements, text="Achievement").pack()
        self.achievement_entry = ttk.Entry(self.tab_achievements, width=60)
        self.achievement_entry.pack()

        ttk.Button(self.tab_achievements, text="Add Achievement", command=self.add_achievement).pack(pady=5)

    def add_achievement(self):
        self.achievements.append(self.achievement_entry.get())
        messagebox.showinfo("Added", "Achievement added successfully")

    # ---------------- GENERATE ----------------
    def generate_tab(self):
        ttk.Button(
            self.tab_generate,
            text="Generate Resume PDF",
            command=self.generate_resume
        ).pack(pady=50)

    def generate_resume(self):
        resume = Resume(
            name=self.name_entry.get(),
            email=self.email_entry.get(),
            mobile=self.mobile_entry.get(),
            education=self.education,
            skills=self.skills_entry.get(),
            experience=self.experience,
            projects=self.projects,
            achievements=self.achievements,
            activities=self.activities_text.get("1.0", "end").strip()
        )

        generate_pdf_with_progress(resume)
        messagebox.showinfo("Success", "Resume PDF generated successfully!")


if __name__ == "__main__":
    root = tk.Tk()
    app = ResumeGUI(root)
    root.mainloop()
