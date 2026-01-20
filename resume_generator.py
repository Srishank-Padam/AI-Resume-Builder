def generate_resume(data):
    resume = f"""
{data['name'].upper()}

CAREER OBJECTIVE
Aspiring {data['role']} with strong technical skills and hands-on project experience.
Seeking an opportunity to apply AI and software development knowledge in a real-world environment.

EDUCATION
{data['education']}

SKILLS
{data['skills']}

PROJECTS
{data['projects']}

EXPERIENCE
{data['experience']}
"""
    return resume.strip()


def generate_cover_letter(data):
    letter = f"""
Dear Hiring Manager,

I am writing to apply for the position of {data['role']}.
I am currently pursuing my studies and have developed strong skills in {data['skills']}.

Through projects such as {data['projects'].splitlines()[0]},
I have gained hands-on experience in problem-solving and application development.

I am eager to contribute, learn, and grow in a professional environment.

Sincerely,
{data['name']}
"""
    return letter.strip()
