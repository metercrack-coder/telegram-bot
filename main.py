import telebot

# Replace with your bot token from @BotFather
BOT_TOKEN = 'YOUR_BOT_TOKEN_HERE'

bot = telebot.TeleBot(8549014772:AAE5xvEKCiJfipPkyli1DFZxK0lop2HBhg0)

# Handle /start command
@bot.message_handler(commands=['start'])
def send_welcome(message):
    user_name = message.from_user.first_name
    welcome_text = f"""
🌟 Welcome to RETSA, {user_name}! 🌟

We're thrilled to have you here! ✨

Discover our exclusive collection of premium products designed just for you.

How can I assist you today? Feel free to ask me anything! 💫
    """
    bot.reply_to(message, welcome_text)

# Handle all text messages
@bot.message_handler(func=lambda message: True)
def echo_message(message):
    user_name = message.from_user.first_name
    bot.reply_to(message, f"Thank you for reaching out, {user_name}! 😊\n\nI received your message: '{message.text}'\n\nHow else can I help you today?")

# Start the bot
print("Bot is running...")
bot.polling()