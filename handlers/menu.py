from aiogram import Router, types, F
from keyboards.inline import social_kb, donat_menu_kb
import os

from database import get_latest_donat_by_category


router = Router()


async def _send_latest(message: types.Message, category: str):
    row = get_latest_donat_by_category(category)
    if not row:
        await message.answer("❌ Hali bu bo‘limga donat qo‘shilmagan.")
        return

    title, desc, image_path = row
    caption = f"📌 {title}\n\n{desc}".strip()

    if image_path and os.path.exists(image_path):
        await message.answer_photo(types.FSInputFile(image_path), caption=caption)
    else:
        await message.answer(caption)

@router.message(F.text == "🌐 Ijtimoiy tarmoqlar")
async def menu_social(message: types.Message):
    await message.answer("🌐 Ijtimoiy tarmoqlarimiz:", reply_markup=social_kb())


@router.message(F.text == "🎁 Donat Servis")
async def menu_donat_service(message: types.Message):
    await message.answer("🎁 Donat bo‘limlarini tanlang:", reply_markup=donat_menu_kb())


@router.message(F.text == "🏟 Stadion")
async def menu_stadion(message: types.Message):
    await _send_latest(message, "stadion")


@router.message(F.text == "⚡ Dream Club")
async def menu_dream(message: types.Message):
    await _send_latest(message, "dream")


@router.message(F.text == "🎟 Sitikerlar")
async def menu_stickers(message: types.Message):
    await _send_latest(message, "stickers")


@router.message(F.text == "Tanga🪙-olmos💎 yigʻdirish")
async def menu_coins_gems(message: types.Message):
    await message.answer("🪙 Tanga / 💎 Olmos yigʻdirish bo‘limi. Admin bilan bog‘laning.")


@router.message(F.text == "Telegram 📱")
async def menu_telegram(message: types.Message):
    await message.answer("📱 Telegram bo‘limi (inline linklarni qo‘shamiz).")


@router.message(F.text == "🤖 Bot yaratuvchisi")
async def menu_creator(message: types.Message):
    await message.answer("🤖 Bot yaratuvchisi (link qo‘shamiz).")
