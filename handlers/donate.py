import os
from aiogram import Router, types, F
from database import get_latest_donat_by_category

router = Router()

@router.callback_query(F.data.startswith("donat:"))
async def donat_show(call: types.CallbackQuery):
    category = call.data.split(":", 1)[1]
    row = get_latest_donat_by_category(category)

    if not row:
        await call.message.answer("❌ Hali bu bo‘limga donat qo‘shilmagan.")
        await call.answer()
        return

    title, desc, image_path = row
    if image_path and os.path.exists(image_path):
        await call.message.answer_photo(types.FSInputFile(image_path), caption=f"📌 {title}\n\n{desc}")
    else:
        await call.message.answer(f"📌 {title}\n\n{desc}")

    await call.answer()
