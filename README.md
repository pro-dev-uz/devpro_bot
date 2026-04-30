# DevPro Bot 🤖

A professional Telegram bot for managing IT service requests. Built with Python and aiogram 3, deployed on Railway cloud platform.

## Live Demo

**Bot:** [@devproo_bot](https://t.me/devproo_bot)  
**Cloud Platform:** Railway.app  
**GitHub:** [pro-dev-uz/devpro_bot](https://github.com/pro-dev-uz/devpro_bot)

## Features

- Multi-language support (Uzbek, Russian, English)
- Service request form (name, phone, project description)
- Automatic request routing to admin group
- SQLite database for storing user data and requests
- Rate limiting and spam protection middleware
- Request numbering and tracking system

## Tech Stack

- **Language:** Python 3.12
- **Framework:** aiogram 3.x
- **Database:** SQLite (aiosqlite)
- **Cloud:** Railway.app (PaaS)
- **Storage:** File-based SQLite database

## Project Structure

```
devpro_bot/
├── bot.py              # Main entry point
├── config.py           # Configuration & environment variables
├── states.py           # FSM states for conversation flow
├── keyboards.py        # Telegram keyboard layouts
├── handlers/           # Message and callback handlers
│   ├── start.py        # /start command handler
│   ├── request.py      # Service request flow handler
│   └── common.py       # Common handlers
├── database/           # Database layer
│   ├── db.py           # Connection and initialization
│   └── models/         # Data models
├── middlewares/        # Custom middlewares
│   ├── auth.py         # Authentication middleware
│   ├── throttle.py     # Rate limiting
│   ├── locale.py       # Language detection
│   └── group_filter.py # Group message filter
├── locales/            # Translation files
│   ├── uz.py           # Uzbek
│   ├── ru.py           # Russian
│   └── en.py           # English
├── requirements.txt    # Python dependencies
├── nixpacks.toml       # Railway build config
└── railway.json        # Railway deployment config
```

## Requirements

```
aiogram>=3.24.0
aiosqlite>=0.20.0
python-dotenv>=1.0.1
```

## Environment Variables

Create a `.env` file based on `.env.example`:

```env
BOT_TOKEN=your_telegram_bot_token
GROUP_ID=your_admin_group_id
BOT_ADMINS=your_telegram_user_id
```

## Local Setup

```bash
# Clone repository
git clone https://github.com/pro-dev-uz/devpro_bot.git
cd devpro_bot

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your values

# Run the bot
python bot.py
```

## Deployment (Railway)

1. Push code to GitHub
2. Create new project on [railway.app](https://railway.app)
3. Connect GitHub repository
4. Add environment variables in Railway dashboard:
   - `BOT_TOKEN`
   - `GROUP_ID`
   - `BOT_ADMINS`
5. Deploy automatically triggers

## How It Works

1. User sends `/start` to the bot
2. Bot asks to select language (UZ/RU/EN)
3. User selects a service type (Telegram Bot, Web Site, Mobile App, etc.)
4. Bot collects: full name → phone number → project description → additional info
5. Request is saved to SQLite database
6. Admin group receives full request notification with user details
7. User receives confirmation with request number

## Screenshots

### Bot Conversation Flow
![Bot Start](screenshots/bot_start.png)
<img width="752" height="1458" alt="image" src="https://github.com/user-attachments/assets/40ad0860-24d9-4dd1-b6cb-fc363b61100c" />

![Bot Request Process](screenshots/bot_request.png)
<img width="728" height="1050" alt="image" src="https://github.com/user-attachments/assets/22eca0d1-18da-4800-9399-12a1aededdf8" />

![Request Confirmed](screenshots/bot_confirmed.png)
<img width="913" height="1489" alt="image" src="https://github.com/user-attachments/assets/398639b5-3e8f-45e7-b715-4f8f4ec08cbe" />


### Admin Panel
![Admin Group Notification](screenshots/admin_group.png)
<img width="746" height="541" alt="image" src="https://github.com/user-attachments/assets/8d8c9775-2a82-43f2-bc2f-3ac0c97413a1" />

### Cloud Deployment
![Railway Dashboard](screenshots/railway_dashboard.png)
<img width="1698" height="733" alt="image" src="https://github.com/user-attachments/assets/f5dc716d-8a91-4670-a4a9-58a3fd8aee20" />

