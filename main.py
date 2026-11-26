import os
from telegram.ext import Application, MessageHandler, CommandHandler, filters
from telegram import ReplyKeyboardMarkup

token = os.environ.get("TELEGRAM_BOT_TOKEN")

LIST_TO_ANKI = "List to Anki Deck"

def read_vocabulary(message):
    lines = message.splitlines()
    words = []

    for line in lines:
        line = line.strip()
        if line != "":
            words.append(line)

    return words

async def show_menu(update, context):
    context.user_data.clear()
    keyboard = ReplyKeyboardMarkup([[LIST_TO_ANKI]], resize_keyboard=True)
    await update.message.reply_text("Choose an option:", reply_markup=keyboard)

async def handle_message(update, context):

    text = update.message.text
    if text == LIST_TO_ANKI:
        context.user_data["mode"] = LIST_TO_ANKI
        await update.message.reply_text("Please send me the list of words, one per line.")
        return

    if context.user_data.get("mode") == LIST_TO_ANKI:
        words = read_vocabulary(text)
        if not words:
            await update.message.reply_text("The list is empty. Please send a valid list of words.")
            return

        await update.message.reply_text(f"Received {len(words)} words. Anki deck creation is not implemented yet.")
        context.user_data.clear()
        return

    if context.user_data.get("mode") is None:
        await update.message.reply_text("Please choose an option from the menu first.")
        return



app = Application.builder().token(token).build()
app.add_handler(CommandHandler("start", show_menu))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
app.run_polling()