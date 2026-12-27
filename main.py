
from config import API_TOKEN
import telebot
import json
import os
from datetime import datetime

bot = telebot.TeleBot(token=API_TOKEN)

# Zyro telegram bot - Learning Git workflow
# Practising Git branches with Zyro

submitted_users = set()  # Set to store user IDs who have submitted feedback

@bot.message_handler(commands=['start'])
def welcome(message):
    welcome_text = f'user {message.from_user.first_name}, welcome to the bot!'
    bot.send_message(message.chat.id, welcome_text)

@bot.message_handler(commands=['help'])
def help_command(message):
    help_text = (
    "Available Commands \n\n" 
    "/start - Start the bot\n"
    "/help - veiw available commands\n"
    "/about - Learn about this bot\n"
    "/contact - Veiw contact information\n"
    "/time - Check the current time\n"
    "/date - Check today's date\n"
    "/id - Get your Telegram user ID\n"
    "/feedback - Share your feedback"
    )
    bot.send_message(message.chat.id, help_text)

@bot.message_handler(commands=['about'])
def about_command(message):
    about_text =(
     f"Hey {message.from_user.first_name}! \n\n"
     "I'm a simple Telegram bot built with Python.\n" 
     "I'm designed to provide useful information, " 
     "respond to messages, and offer helpful features.\n\n"
     "I'm still growing, with more features on the way." 
     "Thanks for using me!"
    )
    bot.send_message(message.chat.id, about_text)

@bot.message_handler(commands=['time'])
def time_command(message):
    current_time = datetime.now()
    formatted_time = current_time.strftime("%I: %M %p")
    bot.send_message(message.chat.id, f'The current time is: {formatted_time}')

@bot.message_handler(commands=['date'])
def date_command(message):
    current_date = datetime.now()
    formatted_date = current_date.strftime("%B %d, %Y")
    bot.send_message(message.chat.id, f'Todays date is: {formatted_date}')

@bot.message_handler(commands=['id'])
def id_command(message):
    user_id = message.from_user.id
    bot.send_message(message.chat.id, f'Your user ID is {user_id}')

def load_submitted_users():
    try:
        with open("submitted_users.json", "r") as file:
            users = set(json.load(file))
    except FileNotFoundError:
        users = set()
    return users

def save_submitted_users(users):
    with open("submitted_users.json", "w") as file:
        json.dump(list(users), file)

submitted_users = load_submitted_users()

@bot.message_handler(commands=['feedback'])
def feedback_command(message):
    user_id = message.from_user.id
    
    if user_id in submitted_users:
        bot.reply_to(message, "You've already submitted feedback. Thank you!")
        return 
    
    msg = bot.reply_to(message, "Please share your feedback!")
    bot.register_next_step_handler(msg, process_feedback)

def process_feedback(message):
    if not message.text:
        msg = bot.reply_to(message, "Please send your feedback as text.")
        bot.register_next_step_handler(msg, process_feedback)
        return
    
    user_id = message.from_user.id
    timestamp = datetime.now().strftime("%d-%m-%Y %I:%M %p")
    user_name = message.from_user.first_name
    feedback = message.text.strip()
    if feedback:
        print("Current working directory:", os.getcwd())
        print("Feedback file location:", os.path.abspath("feedback.txt"))
        with open("feedback.txt", "a") as file:
            file.write(f"[{timestamp}] - {user_name}: {feedback}\n")
        submitted_users.add(user_id)
        save_submitted_users(submitted_users)
        bot.reply_to(message, "Thank you for your feedback! I appreciate it.")

    else:
        msg = bot.reply_to(message, "Feedback cannot be empty. Please try again.")
        bot.register_next_step_handler(msg, process_feedback)

@bot.message_handler(commands=['feedback_count'])
def feedback_count_command(message):
    try:
        with open("feedback.txt", "r") as file:
            feedback_lines = file.readlines()
            feedback_count = len(feedback_lines)
            counter = 0
            for line in feedback_lines:
                line = line.strip()
                if line:
                    counter += 1

            bot.reply_to(message, f"Total feedback submissions: {counter}")
    except FileNotFoundError:
        bot.reply_to(message, f"No feedback has been submitted yet.")
          
@bot.message_handler(func=lambda message: True)
def reply_hello(message):

 #list of greetings and responses 
    greetings = ["hello", "hi", "hey", "hello there"]

    how_are_you_messages = [
            "how are you?",
            "how are you",
            "how's it going?",
            "how are you doing?"
        ]
    
    greetings1 = ["bye", "goodbye"]

    thanks_messages = ["thanks", "thank you", "ty", "thx",
                       "thank you very much", "thanks a lot", "thanks a bunch"]

    if message.text and message.text.lower() in greetings:
        bot.reply_to(message, text='Wagwan! How are you doing?')

    elif message.text and message.text.lower() == "good morning":
        bot.reply_to(message, text='Good morning! Hope you\'ve a wonderful day!')

    elif message.text and message.text.lower() in how_are_you_messages:
        bot.reply_to(message, text='I am doing great, thanks for asking!')

    elif message.text and message.text.lower() == "what's your name?":
        bot.reply_to(message, text='I\'m your friendly Telegram bot!')

    elif message.text and message.text.lower() in thanks_messages:
        bot.reply_to(message, text='You\'re welcome! Always happy to help!')

    elif message.text and message.text.lower() in greetings1:
        bot.reply_to(message, text='Catch you later!')

    else:
        bot.reply_to(message, text="Sorry I don't understand that yet.")

"""
@bot.message_handler(func=lambda message: True)
def reply_func(message):
    bot.reply_to(message, text='Your message has been received!')
"""


bot.polling()