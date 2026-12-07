print("Hello! I am the college helper. Type bye to stop.") 
 
while True: 
    question = input("You: ").lower() 
    if question == "bye": 
        print("Bot: Goodbye!") 
        break 
    elif "library" in question: 
        print("Bot: The library is open 8:30 am to 6:00 pm, Monday to Saturday.") 
    elif "bus" in question: 
        print("Bot: Apply for a bus pass at the transport office.") 
    elif "exam" in question: 
        print("Bot: The exam schedule is available on the college website.")
    elif "attendance" in question:
        print("Bot: You need at least 75% attendance to write the exam.")
    elif "college" in question:
        print("Bot: The college name is JJ College of Engineering and Technology.")
    elif "hostel" in question:
        print("Bot: The hostel is available for students from other cities.")
    elif "department" in question:
        print("Bot: The college has departments for Science, Arts, and Commerce.")
    elif "admission" in question:
        print("Bot: Admission is open for the academic year 2026-2027. Please visit the college website for details.")
    elif "courses" in question:
        print("Bot: The college offers undergraduate and postgraduate courses in various fields.")
    elif "faculty" in question:
        print("Bot: The college has experienced faculty members in each department.")
    elif "events" in question:
        print("Bot: The college organizes cultural and technical events throughout the year.")  
    elif "sports" in question:
        print("Bot: The college has facilities for various sports including cricket, football, and basketball.")
    elif "scholarships" in question:
        print("Bot: The college provides scholarships based on merit and financial need.")
    elif "placements" in question:
        print("Bot: The college has a dedicated placement cell that helps students with job opportunities.")
    elif "research" in question:
        print("Bot: The college encourages research activities and has research labs in various departments.")
    elif "alumni" in question:
        print("Bot: The college has an active alumni network that organizes events and supports current students.")
    elif "contact" in question:
        print("Bot: You can contact the college office at +91-1234567890 or email at info@jjcollege.edu.in")
    elif "website" in question:
        print("Bot: The college website is www.jjcollege.edu.in")
    elif "blocks" in question:
        print("Bot: The college has multiple blocks including the Administrative block, Radhakrishnan block, and APJ Abdul Kalam block.")
    elif "office" in question:
        print("Bot: The college office is located in the Administrative block and is open from 9:00 am to 5:00 pm.")
    else: 
        print("Bot: I do not know. Please contact the office.") 