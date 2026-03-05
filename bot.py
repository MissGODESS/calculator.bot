from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Updater, CallbackQueryHandler, CommandHandler, CallbackContext
from config import BOT_TOKEN

user_data = {}

def start(update: Update, context: CallbackContext):
    chat_id = update.message.chat_id
    user_data[chat_id] = ""

    update.message.reply_text(
        "🧮 Calculator Bot",
        reply_markup=calculator_keyboard()
    )

def calculator_keyboard():
    keyboard = [
        [
            InlineKeyboardButton("7", callback_data="7"),
            InlineKeyboardButton("8", callback_data="8"),
            InlineKeyboardButton("9", callback_data="/")
        ],
        [
            InlineKeyboardButton("4", callback_data="4"),
            InlineKeyboardButton("5", callback_data="5"),
            InlineKeyboardButton("6", callback_data="*")
        ],
        [
            InlineKeyboardButton("1", callback_data="1"),
            InlineKeyboardButton("2", callback_data="2"),
            InlineKeyboardButton("3", callback_data="-")
        ],
        [
            InlineKeyboardButton("0", callback_data="0"),
            InlineKeyboardButton("%", callback_data="%"),
            InlineKeyboardButton("+", callback_data="+")
        ],
        [
            InlineKeyboardButton("C", callback_data="C"),
            InlineKeyboardButton("=", callback_data="=")
        ]
    ]

    return InlineKeyboardMarkup(keyboard)

def button(update: Update, context: CallbackContext):
    query = update.callback_query
    chat_id = query.message.chat.id
    data = query.data

    if chat_id not in user_data:
        user_data[chat_id] = ""

    if data == "C":
        user_data[chat_id] = ""

    elif data == "=":
        try:
            user_data[chat_id] = str(eval(user_data[chat_id]))
        except:
            user_data[chat_id] = "Error"

    else:
        user_data[chat_id] += data

    query.edit_message_text(
        text=f"🧮 {user_data[chat_id] if user_data[chat_id] else '0'}",
        reply_markup=calculator_keyboard()
    )

def main():
    updater = Updater(BOT_TOKEN, use_context=True)

    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CallbackQueryHandler(button))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
