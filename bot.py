import telebot
from telebot.types import LabeledPrice

BOT_TOKEN = 9297396005:AAGk3u-ksVdLaValD775aZmll5xT4JRMc7A
bot = telebot.TeleBot(BOT_TOKEN)

invoice_link = bot.create_invoice_link(
    title="Умный будильник PREMIUM",
    description="Полный доступ ко всем функциям на 30 дней",
    payload="alarm_premium_30d",
    provider_token="",
    currency="XTR",
    prices=[LabeledPrice(label="Premium 30 дней", amount=150)]
)
print("\nТВОЯ ССЫЛКА НА ОПЛАТУ:", invoice_link, "\n")

@bot.pre_checkout_query_handler(func=lambda query: True)
def checkout(pre_checkout_query):
    bot.answer_pre_checkout_query(pre_checkout_query.id, ok=True)
    print("Подтверждён платёж от:", pre_checkout_query.from_user.id)

@bot.message_handler(content_types=['successful_payment'])
def got_payment(message):
    bot.send_message(message.chat.id, "⭐ Оплата 150 Stars прошла успешно! Premium активирован на 30 дней.")

print("Бот запущен и ждёт оплаты...")
bot.infinity_polling(skip_pending=True)
