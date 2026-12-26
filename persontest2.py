
import tkinter as tk
from pathlib import Path

root = tk.Tk()
root.title("MBTI Personality Test")
root.geometry("750x850")
root.configure(bg="#EDE7F6")
root.resizable(False, False)

image_folder = Path(__file__).resolve().parent / "persontest"

questions = [
    ("At a party, you usually:", "Talk to many people", "Talk to a few close people", "EI", "E", "I"),
    ("You feel energized by:", "Being around people", "Spending time alone", "EI", "E", "I"),
    ("When working in a group, you:", "Share your ideas openly", "Think before speaking", "EI", "E", "I"),
    ("Your ideal weekend is:", "Going out with friends", "Relaxing at home", "EI", "E", "I"),

    ("You prefer information that is:", "Practical and realistic", "Theoretical and imaginative", "SN", "S", "N"),
    ("You focus more on:", "Present realities", "Future possibilities", "SN", "S", "N"),
    ("You prefer learning through:", "Practical examples", "Concepts and theories", "SN", "S", "N"),
    ("You are more interested in:", "What is happening now", "What could happen in future", "SN", "S", "N"),

    ("When making decisions, you prioritize:", "Logic and facts", "Feelings and values", "TF", "T", "F"),
    ("During an argument, you focus on:", "Finding the correct answer", "Maintaining harmony", "TF", "T", "F"),
    ("You usually:", "Make objective decisions", "Consider people's emotions", "TF", "T", "F"),
    ("You value more:", "Fairness and truth", "Empathy and understanding", "TF", "T", "F"),

    ("Your working style is:", "Planned and organized", "Flexible and spontaneous", "JP", "J", "P"),
    ("You prefer:", "Having a fixed schedule", "Going with the flow", "JP", "J", "P"),
    ("When completing tasks, you:", "Finish them early", "Work closer to the deadline", "JP", "J", "P"),
    ("Your lifestyle is usually:", "Structured and predictable", "Open to changes", "JP", "J", "P")
]

personalities = {
    "INTJ": {
        "name": "The Architect",
        "description": "You are strategic, independent and analytical. You enjoy solving complex problems and planning for the future.",
        "strengths": "Strategic thinking, independence, determination and problem-solving.",
        "careers": "Software Developer, Engineer, Scientist, Data Analyst, Architect, Researcher."
    },
    "INTP": {
        "name": "The Logician",
        "description": "You are curious, logical and imaginative. You enjoy exploring ideas and understanding how things work.",
        "strengths": "Creativity, analytical thinking, curiosity and originality.",
        "careers": "Researcher, Programmer, Scientist, Data Scientist, Professor, Systems Analyst."
    },
    "ENTJ": {
        "name": "The Commander",
        "description": "You are confident, ambitious and organized. You naturally enjoy taking charge and achieving goals.",
        "strengths": "Leadership, strategic planning, confidence and decision-making.",
        "careers": "Entrepreneur, Manager, Business Analyst, Lawyer, Consultant, Project Manager."
    },
    "ENTP": {
        "name": "The Debater",
        "description": "You are energetic, innovative and curious. You enjoy challenging ideas and finding creative solutions.",
        "strengths": "Innovation, communication, adaptability and problem-solving.",
        "careers": "Entrepreneur, Marketing Strategist, Consultant, Product Manager, Journalist, Developer."
    },
    "INFJ": {
        "name": "The Advocate",
        "description": "You are thoughtful, empathetic and idealistic. You care about meaningful goals and helping others.",
        "strengths": "Empathy, insight, creativity and determination.",
        "careers": "Psychologist, Counselor, Writer, Teacher, HR Specialist, Social Worker."
    },
    "INFP": {
        "name": "The Mediator",
        "description": "You are imaginative, sensitive and guided by your values. You appreciate creativity and individuality.",
        "strengths": "Creativity, empathy, open-mindedness and idealism.",
        "careers": "Writer, Designer, Artist, Psychologist, Teacher, Content Creator."
    },
    "ENFJ": {
        "name": "The Protagonist",
        "description": "You are supportive, inspiring and people-oriented. You enjoy motivating others and building connections.",
        "strengths": "Leadership, communication, empathy and teamwork.",
        "careers": "Teacher, Manager, Counselor, HR Specialist, Public Relations Specialist, Coach."
    },
    "ENFP": {
        "name": "The Campaigner",
        "description": "You are enthusiastic, creative and outgoing. You enjoy exploring possibilities and connecting with people.",
        "strengths": "Enthusiasm, creativity, communication and adaptability.",
        "careers": "Entrepreneur, Journalist, Designer, Marketing Specialist, Writer, Consultant."
    },
    "ISTJ": {
        "name": "The Logistician",
        "description": "You are responsible, practical and detail-oriented. You value reliability and structured approaches.",
        "strengths": "Discipline, organization, reliability and attention to detail.",
        "careers": "Accountant, Engineer, Administrator, Financial Analyst, Auditor, Data Analyst."
    },
    "ISFJ": {
        "name": "The Defender",
        "description": "You are caring, dependable and observant. You enjoy supporting others and creating stability.",
        "strengths": "Patience, responsibility, loyalty and attention to detail.",
        "careers": "Teacher, Nurse, Counselor, Healthcare Administrator, HR Specialist, Social Worker."
    },
    "ESTJ": {
        "name": "The Executive",
        "description": "You are organized, practical and confident. You appreciate clear responsibilities and efficient systems.",
        "strengths": "Leadership, organization, decisiveness and reliability.",
        "careers": "Manager, Business Administrator, Project Manager, Engineer, Entrepreneur, Operations Analyst."
    },
    "ESFJ": {
        "name": "The Consul",
        "description": "You are friendly, cooperative and supportive. You enjoy helping people and maintaining positive relationships.",
        "strengths": "Teamwork, communication, empathy and responsibility.",
        "careers": "Teacher, Healthcare Professional, HR Specialist, Event Planner, Counselor, Customer Relations."
    },
    "ISTP": {
        "name": "The Virtuoso",
        "description": "You are practical, observant and independent. You enjoy understanding systems and solving hands-on problems.",
        "strengths": "Troubleshooting, adaptability, practical thinking and observation.",
        "careers": "Mechanical Engineer, Technician, Programmer, Forensic Analyst, Pilot, Cybersecurity Analyst."
    },
    "ISFP": {
        "name": "The Adventurer",
        "description": "You are creative, sensitive and open-minded. You appreciate personal freedom and hands-on experiences.",
        "strengths": "Creativity, observation, flexibility and empathy.",
        "careers": "Designer, Artist, Photographer, Animator, Fashion Designer, Environmental Specialist."
    },
    "ESTP": {
        "name": "The Entrepreneur",
        "description": "You are energetic, practical and action-oriented. You enjoy challenges and adapting to new situations.",
        "strengths": "Adaptability, confidence, quick thinking and problem-solving.",
        "careers": "Entrepreneur, Sales Manager, Marketing Specialist, Emergency Services, Sports Manager, Consultant."
    },
    "ESFP": {
        "name": "The Entertainer",
        "description": "You are lively, friendly and enthusiastic. You enjoy social experiences and bringing energy to a group.",
        "strengths": "Communication, enthusiasm, friendliness and adaptability.",
        "careers": "Performer, Event Planner, Teacher, Marketing Specialist, Designer, Public Relations Specialist."
    }
}

scores = {
    "EI": 0,
    "SN": 0,
    "TF": 0,
    "JP": 0
}

last_choice = {
    "EI": "I",
    "SN": "N",
    "TF": "F",
    "JP": "P"
}

question_number = 0
result_photo = None

# Heading
heading = tk.Label(
    root,
    text="DISCOVER YOUR PERSONALITY",
    font=("Arial", 22, "bold"),
    bg="#EDE7F6",
    fg="#4527A0"
)
heading.pack(pady=20)

subtitle = tk.Label(
    root,
    text="Answer honestly and discover your MBTI personality type!",
    font=("Arial", 11),
    bg="#EDE7F6",
    fg="#555555"
)
subtitle.pack(pady=5)

progress_label = tk.Label(
    root,
    text="Question 1 of 16",
    font=("Arial", 12, "bold"),
    bg="#EDE7F6",
    fg="#6A1B9A"
)
progress_label.pack(pady=20)

question_label = tk.Label(
    root,
    text="",
    font=("Arial", 17, "bold"),
    wraplength=650,
    bg="#EDE7F6",
    fg="#311B92"
)
question_label.pack(pady=30)

button_a = tk.Button(
    root,
    text="",
    font=("Arial", 12),
    width=45,
    height=2,
    bg="#9575CD",
    fg="white",
    activebackground="#7E57C2",
    command=lambda: answer(0)
)
button_a.pack(pady=12)

button_b = tk.Button(
    root,
    text="",
    font=("Arial", 12),
    width=45,
    height=2,
    bg="#5C6BC0",
    fg="white",
    activebackground="#3949AB",
    command=lambda: answer(1)
)
button_b.pack(pady=12)

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 20, "bold"),
    bg="#EDE7F6",
    fg="#4527A0"
)

image_label = tk.Label(root, bg="#EDE7F6")

description_label = tk.Label(
    root,
    text="",
    font=("Arial", 11),
    wraplength=680,
    justify="center",
    bg="#EDE7F6",
    fg="#333333"
)

strengths_label = tk.Label(
    root,
    text="",
    font=("Arial", 11),
    wraplength=680,
    justify="center",
    bg="#EDE7F6",
    fg="#333333"
)

careers_label = tk.Label(
    root,
    text="",
    font=("Arial", 11),
    wraplength=680,
    justify="center",
    bg="#EDE7F6",
    fg="#333333"
)

restart_button = tk.Button(
    root,
    text="Take Test Again",
    font=("Arial", 12, "bold"),
    bg="#4527A0",
    fg="white",
    padx=20,
    pady=8,
    command=lambda: restart()
)


def show_question():
    global question_number

    if question_number < len(questions):
        q = questions[question_number]

        progress_label.config(
            text="Question " + str(question_number + 1) + " of 16"
        )

        question_label.config(text=q[0])
        button_a.config(text=q[1])
        button_b.config(text=q[2])

    else:
        show_result()


def answer(choice):
    global question_number

    q = questions[question_number]

    dimension = q[3]
    letter_a = q[4]
    letter_b = q[5]

    if choice == 0:
        scores[dimension] += 1
        last_choice[dimension] = letter_a
    else:
        scores[dimension] -= 1
        last_choice[dimension] = letter_b

    question_number += 1
    show_question()


def show_result():
    global result_photo

    button_a.pack_forget()
    button_b.pack_forget()
    question_label.pack_forget()
    progress_label.pack_forget()

    personality = ""

    if scores["EI"] > 0:
        personality += "E"
    elif scores["EI"] < 0:
        personality += "I"
    else:
        personality += last_choice["EI"]

    if scores["SN"] > 0:
        personality += "S"
    elif scores["SN"] < 0:
        personality += "N"
    else:
        personality += last_choice["SN"]

    if scores["TF"] > 0:
        personality += "T"
    elif scores["TF"] < 0:
        personality += "F"
    else:
        personality += last_choice["TF"]

    if scores["JP"] > 0:
        personality += "J"
    elif scores["JP"] < 0:
        personality += "P"
    else:
        personality += last_choice["JP"]

    details = personalities[personality]

    result_label.config(
        text=personality + " - " + details["name"]
    )
    result_label.pack(pady=15)

    image_path = image_folder / (personality + ".png")

    if image_path.exists():
        result_photo = tk.PhotoImage(file=str(image_path))

        # Resize image if necessary
        if result_photo.width() > 300 or result_photo.height() > 300:
            result_photo = result_photo.subsample(
                max(1, result_photo.width() // 300),
                max(1, result_photo.height() // 300)
            )

        image_label.config(image=result_photo)
        image_label.pack(pady=10)
    else:
        image_label.config(
            text="Image not found: " + personality + ".png",
            image=""
        )
        image_label.pack(pady=10)

    description_label.config(
        text="ABOUT YOU\n" + details["description"]
    )
    description_label.pack(pady=8)

    strengths_label.config(
        text="YOUR STRENGTHS\n" + details["strengths"]
    )
    strengths_label.pack(pady=8)

    careers_label.config(
        text="POSSIBLE CAREER OPTIONS\n" + details["careers"]
    )
    careers_label.pack(pady=8)

    restart_button.pack(pady=20)


def restart():
    global question_number, result_photo

    question_number = 0
    result_photo = None

    for dimension in scores:
        scores[dimension] = 0

    last_choice["EI"] = "I"
    last_choice["SN"] = "N"
    last_choice["TF"] = "F"
    last_choice["JP"] = "P"

    result_label.pack_forget()
    image_label.pack_forget()
    description_label.pack_forget()
    strengths_label.pack_forget()
    careers_label.pack_forget()
    restart_button.pack_forget()

    progress_label.pack(pady=20)
    question_label.pack(pady=30)
    button_a.pack(pady=12)
    button_b.pack(pady=12)

    show_question()


show_question()

root.mainloop()
