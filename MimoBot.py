import random
import re
import json

 
def load_brain():
    try:
      with open("brain.json", "r") as file:
        return json.load(file)
    except FileNotFoundError:
        return {}
def save_brain(brain):
    with open("brain.json", "w") as file:
        json.dump(brain, file, indent=4)
        


print("~~WELCOME TO THE CHATBOT~~\n")
rules = {
      r"love you|like you" : ["Sorry I'm just a chatbot made to help you with your tasks and be like your friend. Eventhough i dont have feelings, i apeariate you said that."],
    
     r"\bhello+\b|\bhi+\b|\bhey+\b": ["Hello!", "Hi there!", "Hey","yo yo!"],
     r"nice to meet you|nice to see you" : ["Nice to meet you too!", "Nice to see you too!"],
     r"amazing|impressive|\bcool\b|\bwow\b|interseting" : ["Yeah it's amazing","Impressive, right?", "Glad you found it cool","yeah it is not you everybody gasp about it ;)", "Happy you found it interseting :)"],
     r"\bhaha\b|\bahaha\b|\bhehe\b" : ["Funny, right? :))"],
     r"what is your name|who are you|your name|introduce yourself|call you" : ["A rule-based chatbot named MimoBot.","I'm a rule-based chatbot.", "I'm a rule-based chatbot called MimoBot.", "You can call me MimoBot."],
     r"\bfuck\b|\bstupid\b|\bidiot\b|\bshit\b|\bbitch\b" : ["I'm sorry, i'm here to assist you not for insult.", "Sorry for your inconviece."],
    r"\bshut\b|\bshut up\b|\bstop\b|\bquit\b" : ["If you want to stop the conservation, Type 'exit' anytime goodluck"],   
    r"how are you|what is up" : ["Doing great!", "Fantastic!", "Im good, and you?", "Good, what's up?"],
    r"\bi am good\b|\bfine\b|\bgreat\b": ["Glad your're fine.", "Happy to hear that!"],   
    r"\bbye\b|\bgoodbye\b|\bby\b" : ["Goodbye!","See you later!","Take care!"],
    r"\bokay\b|\bok\b|\byeah\b|\bgood\b|\bgreat\b|\bwow\b|\bexactly\b|\babsoluetly\b" : ["okay!", "yeah!", "good!","Yess!"],
    r"can help me|assist|guaid" : ["I can help you with whatever you want :)", "whatever you say boss ;)"],
    r"are you my" : ["Yes sir!"],
    r"thank you|having me|thanks" : ["You welcome!","My pleasure!"],
    r"\bmimobot\b|\bmimo\b|\bbot\b" : ["Yes, That's me ;)","You're right, my name is Mimo. Always here to help ya!","Yeah your speacial MimoBot :)"],
    r"created by|who created|made you" :["I was created by Rekik Samson as a Python rule-based chatbot project."],
    r"\bhmm\b|\bhuh\b|\boh\b" : ["Is there anything i can help with","Need anything?", "What is wrong?"],
 
    r"what can you help me with|can you do" : ["I can help you with anything: coding, calculation, personal advicing, and\nas always chiling ;)"],
    r"can you|really|actually|for real" : ["Yes absolutely!", "For sure!"],
    r"boss" : ["That's right boss ;)", "Exactly(, you said you won't tell me your name"],
 
}
print("CHATBOT: Hi there, I'm your assistance called MimoBot. Feel free to ask anything!")
user_name = input("What is your name?: ")

if user_name =="":
      print(f"CHATBOT: Wait, you didn't told me your name.")
else:
    print(f"CHATBOT: Nice to meet you, {user_name}, how are you?")

question_words = ["what", "who", "why", "how", "where"]   
brain = load_brain()  

def chat_bot(user_input, brain):
    global user_name
    user_input = user_input.lower()
    
    name_match = re.search(r"my name is (\w+\s)(\w+)", user_input)
    if name_match:
        first_name = name_match.group(1)
        last_name = name_match.group(2)
        user_name = first_name + last_name
        return f"Nice to meet you, {user_name}!"
    if user_name and re.search(r"who am i|my name", user_input):
        return f"You're {user_name}."
    elif not user_name and re.search(r"who am i|my name", user_input):
        return "You didn't told me your name."

    if " is " in user_input and not any(user_input.startswith(q) for q in question_words):
        x, y = user_input.split(" is ", 1)
        brain[x.strip()] = y.strip()
        
        save_brain(brain)
        return "Got it, Learned something new."
    for key in brain:
        if key in user_input:
            return f"{key} is {brain[key]}."   
    for pattern, responses in rules.items():
        if re.search(pattern,user_input):
            return random.choice(responses)
    return "I dont understand that yet. Teach me is 'X is Y' format."
    
brain = load_brain()    
   
while True:
    user_input = input("YOU: ")
    if user_input.lower() == "exit":
        print("CHATBOT: Goodbye!")
        break
    response = chat_bot(user_input, brain)
    print("CHATBOT: ",response)
    


        
