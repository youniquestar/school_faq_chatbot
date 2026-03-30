import re
import time

def qa_bot():
    print("Hello! I'm the School Info Bot. Ask me anything about our school.")
    print("Type 'exit' to end the conversation.\n")

    small_talk = {
        "hi": "Hi there! How can I help you today?",
        "hello": "Hello! Ask me anything about our school.",
        "how are you": "I'm doing great—ready to help you!",
        "thanks": "You're welcome!",
        "thank you": "No problem at all!",
        "bye": "Goodbye! Take care.",
    }

    qa_patterns = {
        r"school.*name": "Our school is called Lagos State University of Science and Technology.",
        r"where.*(located|address)": "We're located in Ikorodu.",
        r"(school.*hours|when.*open|when.*close)": "We operate from 8:00 AM to 5:00 PM, Monday through Friday.",
        r"(vice chancellor|head.*school)": "Our vice-chancellor is Prof. Olumuyiwa O. Odunsanya.",
        r"(extracurricular|after.*school.*activities)": "We offer sports, music, chess club, robotics, and more.",
        r"(how.*enroll|admission)": "You can apply online or visit our admissions office.",
        r"(sports|teams.*available)": "We offer basketball, soccer, track and field, tennis and volleyball.",
        r"(dress code|uniform)": "No, students are not required to wear uniforms, however dress code varies depending on the college or department.",
        r"(contact|phone|number)": "You can call us at +234 703 061 1118 or email us at info@lasustech.edu.ng.",
    
         # Student-specific info
        r"(what.courses.(am|are).i.(offering|taking))": "You are enrolled in the following courses: GET202, MCE321 and GET205.",
        r"(when.*next.*class)": "Your next class is at 10:00 AM in ENG 001 at Mechatronics Classroom.",
        r"(who.*course.*advisor)": "Your course advisor is Dr. Balogun.",
        r"(what.*gpa|my.*gpa)": "Your current GPA is 4.18.",
        r"(how.*register.*exams?)": "You can register for exams on the school portal.",
        r"(library.*open.*today)": "Yes, the library is open from 9 AM to 6 PM today.",
        r"(who.*hod.*mechanical.*engineering)": "The HOD of Mechatronics Engineering is Dr. Animashaun Alimasha.",
        r"(how.*submit.*assignment)": "You can submit it at the faculty office.",
    }


    while True:
        user_input = input("You: ").lower().strip()

        if user_input == "exit":
            print("Bot: Thanks for chatting! Have a great day!")
            break

        # Small talk first
        if user_input in small_talk:
            print("Bot:", small_talk[user_input])
            continue

        # Try matching Q&A patterns
        matched = False
        for pattern, response in qa_patterns.items():
            if re.search(pattern, user_input):
                time.sleep(1)
                print("Bot:", response)
                matched = True
                break

        if not matched:
            print("Bot: Hmm, I’m not sure about that. You can ask me things like our admissions, academic programs, or contact info.")

# Run the bot
qa_bot()