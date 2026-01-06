import time
from weasyprint import HTML, CSS
from tqdm import tqdm  # pip install tqdm
import os
from css_templates import CSS_STYLE
os.environ["G_MESSAGES_DEBUG"] = ""


# =========================
# Resume Class
# =========================
class Resume:
    def __init__(self, name, email, mobile, education, skills,
                 experience, projects, achievements, activities):
        self.name = name
        self.email = email
        self.mobile = mobile
        self.education = education
        self.skills = skills
        self.experience = experience
        self.projects = projects
        self.achievements = achievements
        self.activities = activities


# =========================
# PDF Generation with Progress
# =========================
def generate_pdf_with_progress(resume, filename="Resume.pdf"):
    # Count total items for progress bar
    total_steps = 2 + len(resume.education) + len(resume.skills.split(",")) + \
                  len(resume.experience) + len(resume.projects) + len(resume.achievements) + \
                  (1 if resume.activities else 0) + 1

    with tqdm(total=total_steps, desc="Generating PDF", bar_format="{l_bar}{bar}| {n_fmt}/{total_fmt}") as pbar:
        # Step 1: HTML header
        html_content = f"""
        <html>
        <body>

        <div class="header">
            <h1>{resume.name}</h1>
            <div class="meta">{resume.email} | {resume.mobile}</div>
        </div>

        <div class="section">
            <div class="section-title">Summary</div>
            <div class="summary">
                Passionate UX/UI designer with hands-on experience creating user-centered products.
            </div>
        </div>
        """
        pbar.update(1)

        # Step 2: Education
        html_content += '<div class="section"><div class="section-title">Education</div><ul>'
        for edu in resume.education:
            html_content += f"""
            <li><strong>{edu['level']}</strong> — {edu['institution']} |
                {edu['field']} | {edu['duration']} | Score: {edu['score']}
            </li>
            """
            pbar.update(1)
        html_content += '</ul></div>'

        # Step 3: Skills
        html_content += '<div class="section"><div class="section-title">Skills</div><div class="skills">'
        for skill in resume.skills.split(","):
            html_content += f"<span>{skill.strip()}</span>"
            pbar.update(1)
        html_content += '</div></div>'

        # Step 4: Experience
        html_content += '<div class="section"><div class="section-title">Experience</div>'
        for exp in resume.experience:
            duration = exp.get('duration', '')
            location = exp.get('location', '')
            html_content += f"""
            <div class="experience-item">
                <div class="exp-left">
                    {duration}<br>{location}
                </div>
                <div class="exp-right">
                    <h3>{exp['job_role']}</h3>
                    <div class="company">{exp['company_name']}</div>
                    <ul>
            """
            # multiple bullets if needed
            for desc in exp['description'].split("\n"):
                html_content += f"<li>{desc}</li>"
            html_content += """
                    </ul>
                </div>
            </div>
            """
            pbar.update(1)

        html_content += '</div>'

        # Step 5: Projects
        html_content += '<div class="section"><div class="section-title">Projects</div><ul>'
        for proj in resume.projects:
            html_content += f"<li><strong>{proj['name']}</strong>: {proj['description']}</li>"
            pbar.update(1)
        html_content += '</ul></div>'

        # Step 6: Achievements
        html_content += '<div class="section"><div class="section-title">Achievements</div><ul>'
        for ach in resume.achievements:
            html_content += f"<li>{ach}</li>"
            pbar.update(1)
        html_content += '</ul></div>'

        # Step 7: Activities
        if resume.activities:
            html_content += f'<div class="section"><div class="section-title">Other Activities</div><p>{resume.activities}</p></div>'
            pbar.update(1)

        # Step 8: Write PDF
        html_content += "</body></html>"
        stylesheet = CSS(string=CSS_STYLE)
        HTML(string=html_content).write_pdf(filename, stylesheets=[stylesheet])
        pbar.update(1)

    print(f"\nPDF generated successfully: {filename}")


# =========================
# CLI Input
# =========================
def get_user_input():
    name = input("Name: ")
    email = input("Email: ")
    mobile = input("Mobile: ")

    # Education
    education = []
    while input("Add education? (yes/no): ").lower() == "yes":
        education.append({
            "level": input("Level: "),
            "institution": input("Institution: "),
            "field": input("Field: "),
            "duration": input("Duration: "),
            "score": input("Score: ")
        })

    # Skills
    skills = input("Skills (comma-separated): ")

    # Experience
    experience = []
    while True:
        job = input("Job role (or done): ")
        if job.lower() == "done":
            break
        experience.append({
            "job_role": job,
            "company_name": input("Company: "),
            "description": input("Description: "),
            "duration": input("Duration (e.g., 2021-2023): "),
            "location": input("Location (optional): ")
        })

    # Projects
    projects = []
    while True:
        proj_name = input("Project name (or done): ")
        if proj_name.lower() == "done":
            break
        projects.append({
            "name": proj_name,
            "description": input("Description: ")
        })

    # Achievements
    achievements = []
    while True:
        ach = input("Achievement (or done): ")
        if ach.lower() == "done":
            break
        achievements.append(ach)

    # Other activities
    activities = input("Other activities: ")

    return Resume(
        name, email, mobile, education,
        skills, experience, projects,
        achievements, activities
    )


# =========================
# Run App
# =========================
if __name__ == "__main__":
    resume = get_user_input()
    generate_pdf_with_progress(resume)
