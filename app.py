import os
import telebot
from openai import OpenAI

# Получаем переменные окружения
TOKEN = os.getenv("TELEGRAM_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

bot = telebot.TeleBot(TOKEN)
client = OpenAI(api_key=OPENAI_API_KEY)

SYSTEM_PROMPT = """
Ты AI-помощник для блогера.
Пиши живым языком, микс казахский + русский.
Структурируй ответ так:

1. Идея для видео
2. Сценарий Reels (краткий, динамичный)
3. Текст поста
4. 5 заголовков
5. Хештеги

Будь современным, понятным и практичным.
"""

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "Салем 👋\nНапиши тему, и я сделаю:\n"
        "• Идею для видео\n"
        "• Сценарий Reels\n"
        "• Текст поста\n"
        "• Заголовки + хештеги"
    )

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    user_text = message.text

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_text}
            ],
        )

        bot.send_message(
            message.chat.id,
            response.choices[0].message.content
        )

    except Exception as e:
        bot.send_message(
            message.chat.id,
            "Произошла ошибка 😔 Попробуй ещё раз."
        )
        print(e)

bot.infinity_polling()

