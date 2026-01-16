from aiogram import Router, types
from aiogram.filters import CommandStart

from keyboards.reply import main_menu
from database import add_user
from config import ADMINS

router = Router()


@router.message(CommandStart())
async def start_cmd(message: types.Message):
    user = message.from_user
    is_new = add_user(user.id, user.username or "", user.full_name)

    if is_new:
        for admin_id in ADMINS:
            try:
                await message.bot.send_message(
                    admin_id,
                    f"🆕 Yangi user: {user.full_name}\n🆔 {user.id}",
                )
            except Exception:
                pass

    await message.answer(
        "🎮 DLS Donat botiga xush kelibsiz!\n\nPastdagi menyudan bo'lim tanlang:",
        reply_markup=main_menu(),
    )
