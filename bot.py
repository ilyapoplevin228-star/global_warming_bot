import telebot
from telebot import types
from logic import random_fact,picture_sender
from config import TOKEN,QUESTIONS
bot = telebot.TeleBot(TOKEN)
user_progress = {}

def send_question(chat_id, question_index):
    question = QUESTIONS[question_index]

    # Создаём клавиатуру с кнопками-вариантами ответов
    markup = types.ReplyKeyboardMarkup(row_width=1, resize_keyboard=True, one_time_keyboard=True)
    for option in question["options"]:
        markup.add(types.KeyboardButton(option))

    bot.send_message(chat_id, question["text"], reply_markup=markup)


@bot.message_handler(commands=['start'])
def start_bot(message):
    bot.send_message(message.chat.id,'Привет! Я - бот помощник в теме глобального потепления')

@bot.message_handler(commands=['help'])
def help_bot(message):
    bot.send_message(message.chat.id,'доступные команды :\n/help - помощь\n/facts - рандомные интересные факты потеме глобального потепления\n/test - тест на тему глобального потепления\n/picture - забавные и поучительные картинки на тему глобального потепления')

@bot.message_handler(commands=['facts'])
def facts_bot(message):
    bot.send_message(message.chat.id,random_fact())

@bot.message_handler(commands=['test'])
def test_bot(message):
    chat_id = message.chat.id
    user_progress[chat_id] = 0  # начинаем с первого вопроса
    bot.send_message(chat_id, "Привет! Давай проверим, что ты знаешь о глобальном потеплении")
    send_question(chat_id, 0)

@bot.message_handler(commands=['picture'])
def picture_bot(message):
    with open(picture_sender(),'r',encoding='UTF-8') as file:
        picture = file.read()
        bot.send_photo(message.chat.id,picture)

@bot.message_handler(func=lambda message: True)
def check_answer(message):
    chat_id = message.chat.id

    # Если пользователь не нажимал /start
    if chat_id not in user_progress:
        bot.send_message(chat_id, "Напиши /start, чтобы начать викторину.")
        return

    question_index = user_progress[chat_id]
    question = QUESTIONS[question_index]
    correct_answer = question["options"][question["correct"]]

    if message.text == correct_answer:
        bot.send_message(chat_id, "Верно!")
    else:
        bot.send_message(chat_id, f"Неверно. Правильный ответ: {correct_answer}")

    # Переходим к следующему вопросу
    question_index += 1
    user_progress[chat_id] = question_index

    if question_index < len(QUESTIONS):
        send_question(chat_id, question_index)
    else:
        bot.send_message(chat_id, "Викторина окончена! Спасибо за участие 🌱",
        reply_markup=types.ReplyKeyboardRemove())
        del user_progress[chat_id]


bot.polling(none_stop=True)