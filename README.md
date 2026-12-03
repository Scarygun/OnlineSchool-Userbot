# Online School Telegram bot

Independent aiogram bot. No runtime import or database connection to the website folder.

## Menus

- National certificate: 7 subjects, from 299 000 UZS.
- Language certificates: English (IELTS, Multilevel), Russian (TRKI/TORFL), Japanese (JLPT), Korean (TOPIK I/II), from 329 000 UZS.
- Learners over 12: Russian, English, Japanese, Korean, from 229 000 UZS.
- Course details → Apply → consent → name → phone. No exam-type selection.
- 8 FAQ entries, contact details and three interface languages.

`catalog.py` defines stable course IDs and prices. `website_content.json` is a local snapshot of approved website copy. Edit these files in this bot repository when content changes; there is no live dependency on the website.

## Run

Install `requirements.txt`, configure `.env` with BOT_TOKEN, ADMIN_CHAT_IDS and optionally ADMIN_BOT_TOKEN, then run `python3 bot.py`. Do not run two polling instances of the same bot. The bot was not started during this update, and no real admin messages were sent.

Applications use in-memory FSM. They are delivered to configured administrator chats; success is shown only if at least one delivery succeeds. If all fail, the phone step remains available for retry. There is no persistent application database or automatic retry queue in this bot. Restart clears unfinished conversations and selected interface language.

Old course buttons return to the main menu instead of registering removed courses. /start and the main menu clear unfinished applications.
