from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def main_menu():
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🌐 Ijtimoiy tarmoqlar"), KeyboardButton(text="🎁 Donat Servis"), KeyboardButton(text="Tanga🪙-olmos💎 yigʻdirish")],
            [KeyboardButton(text="🏟 Stadion"), KeyboardButton(text="⚡ Dream Club"), KeyboardButton(text="🎟 Sitikerlar")],
            [KeyboardButton(text="Telegram 📱"), KeyboardButton(text="🧑‍💻 admin"), KeyboardButton(text="🤖 Bot yaratuvchisi")],
        ],
        resize_keyboard=True
    )
    return kb
