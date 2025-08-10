import telebot
from telebot import types

# توكن البوت
TOKEN = "7979338324:AAGHORBK_NgKR8m2jj8QRxdeI451pF_1aE4"
bot = telebot.TeleBot(TOKEN)

# أمر /start
@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("ابدا ♥️")
    markup.add(btn1)
    bot.send_message(message.chat.id, "اهلا بيك ❤️ اضغط الزر لتبدأ", reply_markup=markup)

# لما المستخدم يضغط الزر
@bot.message_handler(func=lambda message: message.text == "ابدا ♥️")
def send_welcome(message):
    bot.send_message(message.chat.id, "نورت في البوت 🌟")

print("البوت شغال...")
bot.infinity_polling()