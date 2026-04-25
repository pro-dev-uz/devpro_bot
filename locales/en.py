"""English texts."""

TEXTS = {
    # -- Language selection ------------------------------------
    "choose_lang": (
        "Tilni tanlang / Выберите язык / Choose language:"
    ),
    "lang_changed": "Language changed: English",

    # -- Welcome ----------------------------------------------
    "welcome": (
        "<b>Hello!</b> 👋\n\n"
        "🚀 <b>DevPro</b> — Welcome to our professional IT services bot!\n\n"
        "We offer the following services:\n"
        "🤖 Telegram bot development\n"
        "🌐 Website development\n"
        "📱 Mobile app development\n\n"
        "Choose a service from the menu below:"
    ),

    # -- Registration -----------------------------------------
    "ask_name": "Please enter your <b>name</b>:",
    "name_too_short": "Name is too short. At least 2 characters.",
    "name_too_long": "Name is too long. Maximum 64 characters.",
    "ask_phone": (
        "Thank you, <b>{name}</b>! 👍\n\n"
        "Now enter your <b>phone number</b> or "
        "press the button below:"
    ),
    "phone_invalid": (
        "Invalid phone number.\n"
        "Please enter an Uzbek number, for example:\n"
        "<code>901234567</code> or <code>+998901234567</code>"
    ),
    "registration_done": (
        "✅ <b>Your info has been saved!</b>\n\n"
        "Now describe your project in detail:"
    ),

    # -- Main menu --------------------------------------------
    "main_menu": "Choose a service:",
    "btn_bot": "🤖 Telegram Bot",
    "btn_website": "🌐 Website",
    "btn_app": "📱 Mobile App",
    "btn_suggestion": "💡 Suggestion",
    "btn_complaint": "⚠️ Complaint",
    "btn_change_lang": "🌐 Change language",

    # -- Request flow -----------------------------------------
    "category_selected": (
        "📋 Selected type: <b>{category}</b>\n\n"
        "Please describe your project in detail.\n"
        "What do you want? How should it look?\n\n"
        "📝 <i>At least 10 characters</i>"
    ),
    "description_too_short": "Description is too short. At least 10 characters.",
    "description_too_long": "Description is too long. Maximum 1000 characters.",
    "ask_extra": (
        "Any additional information?\n"
        "For example: <i>budget, deadline, sample links</i>\n\n"
        "Or press «Send»."
    ),
    "btn_add_extra": "📝 Add details",
    "btn_send": "📨 Send",
    "btn_cancel": "❌ Cancel",
    "request_sent": (
        "✅ <b>Your request has been submitted!</b>\n\n"
        "📋 Request number: <b>#{request_id}</b>\n"
        "📌 Type: {category}\n\n"
        "We'll contact you soon! 🤝\n"
        "To submit another request, choose from the menu."
    ),
    "request_cancelled": "❌ Request cancelled.",
    "extra_too_long": "Additional info is too long. Maximum 500 characters.",

    # -- Group message format ---------------------------------
    "group_new_request": (
        "📨 <b>NEW REQUEST #{request_id}</b>\n\n"
        "━━━━━━━━━━━━━━━━━━━\n"
        "👤 Name: <b>{name}</b>\n"
        "📱 Phone: <b>{phone}</b>\n"
        "📎 TG: {tg_link}\n"
        "🆔 ID: <code>{user_id}</code>\n"
        "━━━━━━━━━━━━━━━━━━━\n"
        "📋 Type: <b>{category}</b>\n"
        "📝 Description: {description}\n"
        "💬 Extra: {extra}\n"
        "━━━━━━━━━━━━━━━━━━━\n"
        "⏰ {time}"
    ),

    # -- Other ------------------------------------------------
    "throttle_warning": "Please slow down. ⏳",
    "error": "An error occurred. Please try again later.",
    "group_set": "✅ Group set! ID: <code>{group_id}</code>",
    "no_group": "⚠️ Group not set yet. Add the bot to a group and type /setgroup.",
    "phone_share": "📱 Share number",
    "help": (
        "<b>DevPro Bot Help</b>\n\n"
        "Through this bot you can submit requests to the DevPro team.\n\n"
        "📌 <b>Commands:</b>\n"
        "/start — Restart the bot\n"
        "/help — Help\n"
        "/lang — Change language\n\n"
        "📞 <b>Contact:</b> @devpro_support"
    ),
    "already_registered": "You are already registered! Choose from the menu:",
    "daily_limit": "You've reached the limit of {limit} requests for today. Try again tomorrow.",
}
