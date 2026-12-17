import telebot
token_bot='9187160514:AAG_R0ork-nGjhTkEgx3or86mhFULZLqgMM'

bot=telebot.TeleBot(token_bot)
@bot.message_handler(commands=['start'])
def start_message(message):
    bot.send_message(message.chat.id,'Привет!')

bot.infinity_polling()