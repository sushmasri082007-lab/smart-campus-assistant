def campus_chatbot():
    print("hello! i am your smart campus assisstant.")
    print("ask me about library,canteen,bus,or exam.")
    while True:
        query=input("you").lower()
        if "library" in query:
            print("Bot: library is open from 9am to 8 am.")
        elif "canteen" in query:
            print("Bot:canteen server food from 8 am to 6 pm.")
        elif "bus" in query:
            print("Bot campus bus leaves every 30 minutes from main gate.")
        elif "eaxm" in query:
            print("Bot: exam will start from 15th october.")
        elif "bye" in query:
            print("Bot: goodbye! have a nice day.")
            break
        else:
            print("Bot:sorry,i don't know that yet.")
#funtioin calling
campus_chatbot()

