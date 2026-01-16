import os
from aiogram import Router, types, F
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

from keyboards.inline import admin_panel_kb
from database import users_count, today_users, get_users, add_donat
from config import ADMINS

router = Router()

def admin_only(user_id: int) -> bool:
    return user_id in ADMINS


class BroadcastState(StatesGroup):
    waiting_content = State()


class DonatState(StatesGroup):
    category = State()
    title = State()
    description = State()
    image = State()


@router.message(F.text.in_({"admin", "🧑‍💻 admin", "/admin"}))
async def admin_text_entry(message: types.Message):
    if not admin_only(message.from_user.id):
        await message.answer("❌ Siz admin emassiz")
        return
    await message.answer("🧑‍💻 Admin panel:", reply_markup=admin_panel_kb())


@router.callback_query(F.data == "admin:stats")
async def admin_stats(call: types.CallbackQuery):
    if not admin_only(call.from_user.id):
        await call.answer("No access", show_alert=True)
        return
    await call.message.answer(f"📊 Statistika:\n👥 Foydalanuvchilar: {users_count()}")
    await call.answer()


@router.callback_query(F.data == "admin:today")
async def admin_today(call: types.CallbackQuery):
    if not admin_only(call.from_user.id):
        await call.answer("No access", show_alert=True)
        return

    rows = today_users()
    if not rows:
        await call.message.answer("🆕 Bugun yangi user yo‘q.")
    else:
        msg = "🆕 Bugungi ro‘yxatdan o‘tganlar:\n\n"
        for fullname, username, uid in rows:
            u = f"@{username}" if username else "(username yo‘q)"
            msg += f"• {fullname} {u} | {uid}\n"
        await call.message.answer(msg)

    await call.answer()


@router.callback_query(F.data == "admin:broadcast")
async def admin_broadcast_start(call: types.CallbackQuery, state: FSMContext):
    if not admin_only(call.from_user.id):
        await call.answer("No access", show_alert=True)
        return
    await state.set_state(BroadcastState.waiting_content)
    await call.message.answer("📢 Hammaga yuboriladigan matn yozing yoki rasm yuboring (caption bilan).")
    await call.answer()


@router.message(BroadcastState.waiting_content)
async def admin_broadcast_send(message: types.Message, state: FSMContext):
    if not admin_only(message.from_user.id):
        await state.clear()
        return

    users = get_users()
    sent = 0

    for uid in users:
        try:
            if message.photo:
                await message.bot.send_photo(uid, message.photo[-1].file_id, caption=message.caption or "")
            else:
                await message.bot.send_message(uid, message.text or "")
            sent += 1
        except:
            pass

    await message.answer(f"✅ Yuborildi: {sent} ta userga")
    await state.clear()


@router.callback_query(F.data == "admin:add_donat")
async def donat_add_start(call: types.CallbackQuery, state: FSMContext):
    if not admin_only(call.from_user.id):
        await call.answer("No access", show_alert=True)
        return
    await state.set_state(DonatState.category)
    await call.message.answer("📁 Kategoriya yozing (masalan: dream, coins, gems, stadion, stickers, season):")
    await call.answer()


@router.message(DonatState.category)
async def donat_add_category(message: types.Message, state: FSMContext):
    await state.update_data(category=message.text.strip())
    await state.set_state(DonatState.title)
    await message.answer("📝 Donat nomini yozing (masalan: Dream Club Epic):")


@router.message(DonatState.title)
async def donat_add_title(message: types.Message, state: FSMContext):
    await state.update_data(title=message.text.strip())
    await state.set_state(DonatState.description)
    await message.answer("📄 Donat tavsifi/matnini yozing:")


@router.message(DonatState.description)
async def donat_add_desc(message: types.Message, state: FSMContext):
    await state.update_data(description=message.text.strip())
    await state.set_state(DonatState.image)
    await message.answer("🖼 Rasm yuboring (yoki 'skip' deb yozing):")


@router.message(DonatState.image)
async def donat_add_image(message: types.Message, state: FSMContext):
    data = await state.get_data()
    category = data["category"]
    title = data["title"]
    description = data["description"]

    os.makedirs("media/donats", exist_ok=True)

    if message.text and message.text.lower() == "skip":
        add_donat(category, title, description, None)
        await message.answer("✅ Donat saqlandi (rasmsiz).")
        await state.clear()
        return

    if not message.photo:
        await message.answer("❌ Rasm yuboring yoki 'skip' deb yozing.")
        return

    photo = message.photo[-1]
    file = await message.bot.get_file(photo.file_id)
    image_path = f"media/donats/{photo.file_id}.jpg"
    await message.bot.download_file(file.file_path, image_path)

    add_donat(category, title, description, image_path)
    await message.answer("✅ Donat saqlandi.")
    await state.clear()
