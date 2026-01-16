from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def social_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📸 Instagram", url="https://instagram.com")],
        [InlineKeyboardButton(text="▶️ YouTube", url="https://youtube.com")],
    ])

def donat_menu_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💰 Coins", callback_data="donat:coins")],
        [InlineKeyboardButton(text="💎 Gems", callback_data="donat:gems")],
        [InlineKeyboardButton(text="🎫 Season Pass", callback_data="donat:season")],
        [InlineKeyboardButton(text="🏟 Stadion", callback_data="donat:stadion")],
        [InlineKeyboardButton(text="⚡ Dream Club", callback_data="donat:dream")],
        [InlineKeyboardButton(text="🎟 Sitikerlar", callback_data="donat:stickers")],
    ])

def admin_panel_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📊 Statistika", callback_data="admin:stats")],
        [InlineKeyboardButton(text="🆕 Bugungi userlar", callback_data="admin:today")],
        [InlineKeyboardButton(text="📢 Hammaga xabar", callback_data="admin:broadcast")],
        [InlineKeyboardButton(text="➕ Donat qo‘shish", callback_data="admin:add_donat")],
    ])
