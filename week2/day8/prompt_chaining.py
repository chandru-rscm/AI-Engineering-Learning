import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel
from time import sleep

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("api key not found, errorrrrr")

client=Groq(api_key=my_api_key)
model="openai/gpt-oss-120b"

jd="""Description
Software Development Engineer 6 months Internship – 2027 (In-Person)

Introduction
At Amazon, we hire the best minds in technology to innovate and build on behalf of our customers. The intense focus we have on our customers is why we are one of the world’s most beloved brands – customer obsession is part of our company DNA. Our interns write real software and collaborate with a select group of experienced software development engineers (SDEs) who guide interns on projects that matter to our customers. As an intern, you will be matched to a manager and a mentor. You will have the opportunity to influence the evolution of Amazon technology and lead mission critical projects early in your career. Your design, code, and raw smarts will contribute to solving some of the most complex technical challenges in the areas of distributed systems, data mining, automation, optimization, scalability, and security – just to name a few. In addition to working on an impactful project, you will have the opportunity to engage with Amazonians for both personal and professional development, expand your network, and participate in activities with other interns throughout your internship. No matter the location of your internship, we give you the tools to own your project and learn in a real-world setting. Many of our technologies overlap, and you would be hard pressed to find a team that is not using Amazon Web Services (AWS), touching the catalogue, or iterating services to better personalize for customers. If this opportunity interests you, apply and come chart your own path at Amazon.

Job location
By applying to this position your application will be considered for all locations we hire for in India. This includes but is not limited to Bengaluru, Chennai, Hyderabad, Delhi, Mumbai and Pune.

Duration and Timelines
Amazon internships are full-time (40 hours/week) for 24 - 26 consecutive weeks (six months) with start dates between January - June 2027

Please note that Amazon internships require full-time commitment during the duration of the internship. During the course of internship, interns should not have any conflicts including but not limited to academic projects, classes or other internships/employment. Any exam related details must be shared with the hiring manager to plan for absence during those days. Specific team norms around working hours will be communicated by the hiring/ reporting manager at the time of commencement of internship. Candidates receiving internship will be required to submit declaration of their availability to complete the entire duration of internship duly signed by a competent authority at their University. Internship offer will be subjected to successful submission of the declaration.

Key job responsibilities
• Collaborate with experienced cross-disciplinary Amazonians to conceive, design, and bring innovative products and services to market.
• Design and build innovative technologies in a large distributed computing environment, and help lead fundamental changes in the industry.
• Create solutions to run predictions on distributed systems with exposure to innovative
technologies at incredible scale and speed.
• Build distributed storage, index, and query systems that are scalable, fault-tolerant, low cost, and easy to manage/use.
• Ability to design and code the right solutions starting with broadly defined problems.
• Work in an agile environment to deliver high-quality software.
Basic qualifications
Knowledge of computer science fundamentals such as object-oriented design, operating systems, algorithms, data structures, and complexity analysis
Knowledge of programming languages such as C/C++, Python, Java or Perl
Currently enrolled in a Bachelor’s or Master’s Degree in Computer Science, Computer Engineering, or related field at time of application -Year of Graduation 2027
Preferred qualifications
Previous technical internship(s).
Experience with distributed, multi-tiered systems, algorithms, and relational databases.
Experience in optimization mathematics such as linear programming and nonlinear optimization.
Effectively articulate technical challenges and solutions.
Adept at handling ambiguous or undefined problems as well as ability to think abstractly.
"""

resume="""
CHANDRAMOHAN R S
Electronics and Communication Engineering Student

+91 7010087611 | chandramohanrs218@gmail.com | Karaikal, Puducherry (UT) | LinkedIn | GitHub

**PROFILE**

Final-year Electronics and Communication Engineering student with hands-on experience building end-to-end software solutions, including REST APIs, backend services, and full-stack web applications. Comfortable with object-oriented programming, core data structures and algorithms, and SQL-based databases, with additional exposure to machine learning and AI-assisted development tools such as Claude and GitHub Copilot. Looking to bring this software engineering foundation into a Product Engineering internship.

**SKILLS**

Programming Languages: Python, Java, C, C++
Core CS: Object-Oriented Programming, Git/GitHub
Frameworks & Backend: Django, Flask, FastAPI, REST API Development
Databases: MySQL, SQL, Supabase
AI / ML Tools: Machine Learning fundamentals, Claude, GitHub Copilot, basic Prompt Engineering
Spoken Languages: English, Tamil, Hindi

**PROJECTS**

**StegoWave — Audio Steganography Tool with AES Encryption** | GitHub
- Designed and built a multi-layer audio steganography framework in Python with a modular, object-oriented architecture, hiding images up to 16MB inside a smaller WAV audio file via 2-bit LSB embedding.
- Implemented an AES-256-GCM encryption pipeline (SHA-256, HMAC, PBKDF2 built from scratch) alongside a custom ACAC compression algorithm, achieving 9x–141x adaptive compression with stego-audio PSNR above 61dB and BER = 0.0.
- Built and tested a Flask-based web application exposing the core functionality through REST endpoints.

Tools: Python, Flask, HTML5, CSS, JS (Vanilla), NumPy, Pillow, PyCryptoDome, zlib, wave

**Dynamic RUL Prediction for EV Batteries** | GitHub
- Built a dynamic Remaining Useful Life (RUL) prediction dashboard using LightGBM with physics-based features (internal resistance, temperature, SOH) to forecast EV battery lifespan, validated via Grouped Leave-Cells-Out testing across 124 LFP battery cells.
- Engineered a 90% Conformal Prediction safety bracket guaranteeing worst-case maintenance windows (±122 cycles), reaching 96.79% alert-classification accuracy with sub-1ms inference on automotive microcontrollers.

Tools: LightGBM, scikit-learn, pandas, NumPy, SciPy, Python, Streamlit

**Flight Booking Simulator with Dynamic Pricing** | Quick Preview | GitHub
- Designed and developed a full-stack flight booking system with a FastAPI backend exposing REST APIs, secure login, and MySQL-backed data persistence.
- Implemented dynamic pricing logic that adjusts fares in real time, with backend validation and testing.

Tools: Python, FastAPI, MySQL, HTML, CSS, JavaScript

**EXPERIENCE**

**Research Intern — National Institute of Technology (NIT) Puducherry** | Jun 2026 – Jul 2026
- Worked under faculty guidance in the Department of Electrical and Electronics Engineering, studying machine learning models and applying them to core EEE problems as part of a hands-on research internship.

**Python Developer Intern — Infosys Springboard** | Nov 2025 – Jan 2026
- Completed a 3-month virtual internship focused on the Python technology stack, developing GUI-based applications and backend logic while following structured software engineering practices under industry mentorship.

**EDUCATION**

**Bachelor of Technology, Electronics and Communication Engineering — SASTRA Deemed to be University, Thanjavur, Tamil Nadu** | Aug 2023 – May 2027
CGPA: 7.6528 (as per 6th semester) | Expected Graduation: May 2027
"""

def ask_llm(sys_prompt,user_prompt):
    sys_msg={
        "role":"system",
        "content":sys_prompt
    }
    user_msg={
        "role":"user",
        "content": user_prompt
    }
    msgs=[sys_msg,user_msg]
    response=client.chat.completions.create(model=model,messages=msgs)
    ans=response.choices[0].message.content
    return ans

def step1_resume_extraction():  #extract skills from resume
    sys_prompt="""
    You are a profesional HR assistant. Extract the skills from the candidate's resume provided.
    Only return the skills, no other information. Do not invent skills by yourself.
    Output format: skills should be separated by comma. Just return comma separated skills with no other filler information.
    """
    user_prompt=f"""
    extract the skills from the resume
    {resume}
    """
    return ask_llm(sys_prompt,user_prompt)

def step2_jd_extraction():  #extract skills from resume
    sys_prompt="""
    You are a profesional HR assistant. Extract the skills from the job description provided.
    Only return the skills, no other information. Do not invent skills by yourself.
    Output format: skills should be separated by comma. Just return comma separated skills with no other filler information.
    """
    user_prompt=f"""
    extract the skills from the job description
    {jd}
    """
    return ask_llm(sys_prompt,user_prompt)

def step3_match(candidate,jd):
    sys_prompt="""
    You are a professional HR assistant.
    Compare the skills of candidate and skills required in the JD and generate a final score between 1 and 100. Also produce a short verdict whether is a good fit for the role.
    """
    user_prompt=f"""
    Compare and match the skills:
    Job description: {jd}
    Candidate: {candidate}
    """
    
    return ask_llm(sys_prompt,user_prompt)

candidate=step1_resume_extraction()
sleep(2)
jd=step2_jd_extraction()
sleep(2)
score=step3_match(candidate,jd)
print(score)

        
