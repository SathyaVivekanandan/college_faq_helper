from pathlib import Path

def read_faq(path):
    """Read FAQ file and store sections."""
    sections = []

    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            sections.append({"title": line[3:], "text": ""})

        elif sections and line.strip():
            old = sections[-1]["text"]
            sections[-1]["text"] = (old + " " + line).strip()

    return sections

keywords = {
    "Library timings": [
        "library timing", "library timings",
        "library open", "library hours",
        "when does library open"
    ],

    "Library fines": [
        "library fine", "late book",
        "lost book", "book fine"
    ],

    "College timings": [
        "college timing", "college timings",
        "college hours", "working hours"
    ],

    "Hostel rules": [
        "hostel rules", "hostel timing",
        "hostel gate", "visitor timing"
    ],

    "Hostel fees": [
        "hostel fee", "hostel fees",
        "hostel cost", "hostel charges"
    ],

    "Bus pass": [
        "bus pass", "bus transport",
        "bus facility", "transport"
    ],

    "College tuition fees": [
        "tuition fee", "tuition fees",
        "college fee", "college fees"
    ],

    "Admission fees": [
        "admission fee", "admission fees",
        "joining fee"
    ],

    "Other fees": [
        "other fees", "additional fees",
        "extra charges"
    ],

    "Scholarships": [
        "scholarship", "scholarships",
        "financial aid"
    ],

    "Fee payment": [
        "fee payment", "pay fees",
        "installment", "instalment"
    ],

    "Exam hall ticket": [
        "hall ticket", "exam ticket",
        "exam hall ticket"
    ],

    "Attendance rule": [
        "attendance", "minimum attendance",
        "attendance percentage"
    ],

    "Bonafide certificate": [
        "bonafide", "bonafide certificate"
    ],

    "Admission process": [
        "admission process", "how to apply",
        "how to join", "apply for admission"
    ],

    "Eligibility": [
        "eligibility", "qualification",
        "12th eligibility"
    ],

    "Courses offered": [
        "courses", "course details",
        "available courses", "branches"
    ],

    "College facilities": [
        "college facilities", "facilities",
        "campus facilities"
    ],

    "Sports activities": [
        "sports", "sports activities",
        "games", "extracurricular"
    ],

    "Technical events": [
        "technical events", "hackathon",
        "workshop", "seminar"
    ],

    "Internship opportunities": [
        "internship", "internships"
    ],

    "Placement training": [
        "placement training", "placement preparation",
        "aptitude training"
    ],

    "Placement companies": [
        "placement companies", "companies",
        "recruitment", "company visits"
    ],

    "Campus visit": [
        "campus visit", "college visit",
        "visit college"
    ],

    "College information": [
        "college information", "college details",
        "contact college"
    ]
}


def chatbot(sections):
    print("       COLLEGE FAQ CHATBOT")
    print("\nHello! Welcome to College FAQ.")
    print("Ask me anything about our college.\n")

    print("Available Questions:")

    for number, section in enumerate(sections, start=1):
        print(f"{number}. {section['title']}")

    print("\nType 'exit' to stop.")

    while True:

        question = input("\nYou: ").strip().lower()

        if question == "exit":
            print("Bot: Thank you! Have a nice day.")
            break

        if not question:
            print("Bot: Please enter a question.")
            continue

        matches = []

        for section in sections:

            title = section["title"]

            possible_words = [title.lower()]
            possible_words += keywords.get(title, [])

            for word in possible_words:
                if word in question:
                    matches.append((len(word), section))
                    break

        if matches:

            matches.sort(key=lambda x: x[0], reverse=True)

            best_match = matches[0][1]

            print("\nBot:", best_match["text"])

        else:
            print("\nBot: Sorry, I couldn't find a matching answer.")
            print("Please try another question or contact the college office.")

sections = read_faq("faq.md")
chatbot(sections)