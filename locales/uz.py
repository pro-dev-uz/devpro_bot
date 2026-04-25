"""O'zbek tilidagi matnlar."""

TEXTS = {
    # -- Til tanlash -------------------------------------------
    "choose_lang": (
        "Tilni tanlang / Выберите язык / Choose language:"
    ),
    "lang_changed": "Til o'zgartirildi: O'zbekcha",

    # -- Salomlashuv -------------------------------------------
    "welcome": (
        "<b>Assalomu alaykum!</b> 👋\n\n"
        "🚀 <b>DevPro</b> — Professional IT xizmatlari botiga xush kelibsiz!\n\n"
        "Biz quyidagi xizmatlarni taklif qilamiz:\n"
        "🤖 Telegram botlar yaratish\n"
        "🌐 Web saytlar ishlab chiqish\n"
        "📱 Mobil ilovalar yaratish\n\n"
        "Pastdagi menyudan kerakli xizmatni tanlang:"
    ),

    # -- Ro'yxatdan o'tish ------------------------------------
    "ask_name": "Iltimos, <b>ismingizni</b> kiriting:",
    "name_too_short": "Ism juda qisqa. Kamida 2 belgi kiriting.",
    "name_too_long": "Ism juda uzun. Maksimum 64 belgi.",
    "ask_phone": (
        "Rahmat, <b>{name}</b>! 👍\n\n"
        "Endi <b>telefon raqamingizni</b> kiriting yoki "
        "pastdagi tugmani bosing:"
    ),
    "phone_invalid": (
        "Noto'g'ri telefon raqam.\n"
        "Iltimos, O'zbekiston raqamini kiriting, masalan:\n"
        "<code>901234567</code> yoki <code>+998901234567</code>"
    ),
    "registration_done": (
        "✅ <b>Ma'lumotlaringiz saqlandi!</b>\n\n"
        "Endi loyihangiz haqida batafsil yozing:"
    ),

    # -- Asosiy menyu -----------------------------------------
    "main_menu": "Kerakli xizmatni tanlang:",
    "btn_bot": "🤖 Telegram Bot",
    "btn_website": "🌐 Web Sayt",
    "btn_app": "📱 Mobil Ilova",
    "btn_suggestion": "💡 Taklif",
    "btn_complaint": "⚠️ Shikoyat",
    "btn_change_lang": "🌐 Tilni o'zgartirish",

    # -- Murojaat flow ----------------------------------------
    "category_selected": (
        "📋 Tanlangan turi: <b>{category}</b>\n\n"
        "Iltimos, loyihangiz haqida batafsil yozing.\n"
        "Nimani xohlaysiz? Qanday bo'lishi kerak?\n\n"
        "📝 <i>Kamida 10 belgi yozing</i>"
    ),
    "description_too_short": "Tavsif juda qisqa. Kamida 10 belgi yozing.",
    "description_too_long": "Tavsif juda uzun. Maksimum 1000 belgi.",
    "ask_extra": (
        "Qo'shimcha ma'lumot bormi?\n"
        "Masalan: <i>byudjet, muddat, namuna link</i>\n\n"
        "Yoki «Yuborish» tugmasini bosing."
    ),
    "btn_add_extra": "📝 Qo'shimcha yozish",
    "btn_send": "📨 Yuborish",
    "btn_cancel": "❌ Bekor qilish",
    "request_sent": (
        "✅ <b>Murojaatingiz qabul qilindi!</b>\n\n"
        "📋 Murojaat raqami: <b>#{request_id}</b>\n"
        "📌 Turi: {category}\n\n"
        "Tez orada siz bilan bog'lanamiz! 🤝\n"
        "Yana murojaat qoldirish uchun menyudan tanlang."
    ),
    "request_cancelled": "❌ Murojaat bekor qilindi.",
    "extra_too_long": "Qo'shimcha ma'lumot juda uzun. Maksimum 500 belgi.",

    # -- Guruhga xabar formati --------------------------------
    "group_new_request": (
        "📨 <b>YANGI MUROJAAT #{request_id}</b>\n\n"
        "━━━━━━━━━━━━━━━━━━━\n"
        "👤 Ism: <b>{name}</b>\n"
        "📱 Tel: <b>{phone}</b>\n"
        "📎 TG: {tg_link}\n"
        "🆔 ID: <code>{user_id}</code>\n"
        "━━━━━━━━━━━━━━━━━━━\n"
        "📋 Turi: <b>{category}</b>\n"
        "📝 Tavsif: {description}\n"
        "💬 Qo'shimcha: {extra}\n"
        "━━━━━━━━━━━━━━━━━━━\n"
        "⏰ {time}"
    ),

    # -- Boshqa -----------------------------------------------
    "throttle_warning": "Sekinroq yuboring. ⏳",
    "error": "Xatolik yuz berdi. Keyinroq urinib ko'ring.",
    "group_set": "✅ Guruh o'rnatildi! ID: <code>{group_id}</code>",
    "no_group": "⚠️ Guruh hali o'rnatilmagan. Botni guruhga qo'shing va /setgroup yozing.",
    "phone_share": "📱 Raqamni ulashish",
    "help": (
        "<b>DevPro Bot yordam</b>\n\n"
        "Bu bot orqali siz DevPro jamoasiga murojaat qoldirishingiz mumkin.\n\n"
        "📌 <b>Buyruqlar:</b>\n"
        "/start — Botni qayta ishga tushirish\n"
        "/help — Yordam\n"
        "/lang — Tilni o'zgartirish\n\n"
        "📞 <b>Bog'lanish:</b> @devpro_support"
    ),
    "already_registered": "Siz allaqachon ro'yxatdan o'tgansiz! Menyudan tanlang:",
    "daily_limit": "Bugun {limit} ta murojaat limitiga yetdingiz. Ertaga urinib ko'ring.",
}
