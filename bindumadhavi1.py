# Simple Campus Chatbot / Human

def campus_chatbot():
    print(" Hello! I am your Smart Campus Assistant.")
    print("Ask me about library, canteen, bus, or exam.")

    while True:
        question= input("You: ")
        if "library" in question:
            print("Library is open from 9 AM to 8 PM.")
        elif "canteen" in question:
            print("Canteen serves food from 8 AM to 6 PM.")
        elif "bus" in question:
            print("Campus bus leaves every 30 minutes from main gate.")
        elif "exam" in question:
            print("Exams will start from 15th October.")
        elif "bye" in question:
            print("Goodbye! Have a nice day.")
            break
        else:
            print("Sorry, I don’t know that yet.")
#function calling
campus_chatbot()







