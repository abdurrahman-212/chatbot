import json
import random

# JSON ফাইল থেকে ডেটা লোড করা
def load_intents(file_path):
    """intents.json ফাইল থেকে ডেটা লোড করে।"""
    with open(file_path, 'r', encoding='utf-8') as file:
        data = json.load(file)
    return data

# ব্যবহারকারীর ইনপুটকে প্যাটার্নের সাথে মেলানো
def get_response(user_input, intents_data):
    """ব্যবহারকারীর ইনপুটকে প্যাটার্নের সাথে মিলিয়ে উত্তর প্রদান করে।"""
    # ইনপুটকে ছোট হাতের অক্ষরে (lowercase) পরিবর্তন করা
    user_input = user_input.lower()
    
    # প্রতিটি intent চেক করা
    for intent in intents_data['intents']:
        for pattern in intent['patterns']:
            # যদি প্যাটার্নের সাথে ইনপুটটি মিলে যায়
            if pattern in user_input:
                # সেই intent-এর responses থেকে একটি র্যান্ডম উত্তর নির্বাচন করা
                return random.choice(intent['responses'])
    
    # যদি কোনো ম্যাচ না পাওয়া যায়, তবে default tag এর উত্তর ব্যবহার করা
    for intent in intents_data['intents']:
        if intent['tag'] == 'default':
             return random.choice(intent['responses'])
    
    return "I couldn't find a response."

# মূল চ্যাট ফাংশন
def chat():
    """চ্যাটবটের প্রধান লুপ।"""
    # ডেটা লোড করা
    intents = load_intents('intents.json')
    
    print("🤖 Chatbot: Hello! I'm your simple Chotobot. Type 'quit' to exit.")
    
    while True:
        # ব্যবহারকারীর ইনপুট নেওয়া
        user_input = input("You: ")
        
        # 'quit' লিখলে চ্যাট বন্ধ করা
        if user_input.lower() == 'quit':
            print("🤖 Chatbot: Sad to see you go :(")
            break
            
        # উত্তর তৈরি ও প্রিন্ট করা
        response = get_response(user_input, intents)
        print(f"🤖 Chatbot: {response}")

# প্রোগ্রাম শুরু করা
if __name__ == "__main__":
    chat()