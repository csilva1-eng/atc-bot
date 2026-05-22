# Discord Scheduled Message Bot

## Setup

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Edit `bot.py`:
   - Set `BOT_TOKEN` to your bot token (from Discord Developer Portal → Bot → Token)
   - Set `CHANNEL_ID` to your target channel's ID
     - Enable Dev Mode in Discord settings (Advanced → Developer Mode)
     - Right-click the channel → Copy Channel ID
   - Set `MESSAGE` to whatever you want to send

3. Run the bot:
   ```
   python bot.py
   ```

## Scheduling syntax (CronTrigger)

| Goal                     | Trigger                                          |
|--------------------------|--------------------------------------------------|
| Every day at 9am EST     | `CronTrigger(hour=9, minute=0)`                 |
| Every Mon at 8am EST     | `CronTrigger(day_of_week="mon", hour=8)`        |
| Every hour               | `CronTrigger(minute=0)`                         |
| Weekdays at 5pm EST      | `CronTrigger(day_of_week="mon-fri", hour=17)`   |
| 1st of month at noon EST | `CronTrigger(day=1, hour=12)`                   |

## Keeping it running 24/7

- **VPS/server**: use `pm2` or `systemd` to keep it alive
- **Free option**: Railway.app or Render.com (free tier)
- **Local**: just leave the terminal open (bot stops when you close it)