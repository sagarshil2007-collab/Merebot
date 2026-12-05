import requests 

import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# ================= CONFIG =================
BOT_TOKEN = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")


# Number Info API (10 digit)
NUM_API = "http://rajfflivebot.onrender.com/pub/rajfflive/api"
NUM_KEY = "RAJBOTSOFC"

# Aadhaar Info API (12 digit)
ADHAR_API = "http://rajfflivebot.onrender.com/pub/rajfflive/adhar"
ADHAR_KEY = "RAJBOTSOFC"

JOIN_LINK = "https://t.me/+i0rCt3bv_NxmNmE1"
DEV_LINK = "https://t.me/+i0rCt3bv_NxmNmE1"
# ==========================================

# Start Message â€” Only Spoiler (Black Quote)
FORCE_JOIN_TEXT = (
    "<blockquote expandable>"
    "á´Šá´ÉªÉ´ Ò“á´Ê€ á´á´Ê€á´‡ Ê™á´á´› á´„á´á´…á´‡s á´€É´á´… á´€á´˜ÉªsðŸ”¥\n"
    "sá´‡É´á´… á´€É´Ê É´á´œá´Ê™á´‡Ê€ á´›á´ sá´‡á´€Ê€á´„Êœ á´…á´‡á´›á´€ÉªÊŸsðŸ”¥\n"
    "â€¢ 10 á´…ÉªÉ¢Éªá´› = É´á´œá´Ê™á´‡Ê€ ÉªÉ´Ò“á´\n"
    "â€¢ 12 á´…ÉªÉ¢Éªá´› = á´€á´€á´…Êœá´€á´€Ê€ ÉªÉ´Ò“á´"
    "</blockquote>"
)


def get_join_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("á´Šá´ÉªÉ´", url=JOIN_LINK)]
    ])


def get_result_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("á´…á´‡á´ á´‡ÊŸá´á´˜á´‡Ê€", url=DEV_LINK)]
    ])


# ============ /start COMMAND ============
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        FORCE_JOIN_TEXT,
        parse_mode="HTML",
        reply_markup=get_join_keyboard()
    )


# ============ FORMAT NUMBER INFO (10 digit) ============
def format_number_text(data: dict) -> str:
    if not data.get("status"):
        return "âŒ É´á´œá´Ê™á´‡Ê€ É´á´á´› Ò“á´á´œÉ´á´… á´Ê€ ÉªÉ´á´ á´€ÊŸÉªá´…"

    d = data.get("data", {}) or {}
    results = d.get("results", []) or []
    total = d.get("total_records", len(results))
    number = data.get("query") or d.get("number", "-")
    country = d.get("country", "-")

    header = (
        "ðŸ“± <b>É´á´œá´Ê™á´‡Ê€ ÉªÉ´Ò“á´Ê€á´á´€á´›Éªá´É´</b>\n"
        "â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”\n"
        f"ðŸ”¢ <b>É´á´œá´Ê™á´‡Ê€:</b> <code>{number}</code>\n"
        f"ðŸŒ <b>á´„á´á´œÉ´á´›Ê€Ê:</b> {country}\n"
        f"ðŸ“Š <b>á´›á´á´›á´€ÊŸ Ê€á´‡á´„á´Ê€á´…s:</b> {total}\n"
        f"â±ï¸ <b>Ê€á´‡sá´˜á´É´sá´‡ á´›Éªá´á´‡:</b> {data.get('response_time','-')}\n"
        "â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”\n"
    )

    if not results:
        return header + "\nâŒ É´á´ Ê€á´‡á´„á´Ê€á´…s Ò“á´á´œÉ´á´…"

    blocks = [header]
    for i, item in enumerate(results, 1):
        block = (
            f"\nðŸ”¹ <b>Ê€á´‡á´„á´Ê€á´… #{i}</b>\n"
            f"ðŸ‘¤ É´á´€á´á´‡: <b>{item.get('name','-')}</b>\n"
            f"ðŸ‘¨ Ò“á´€á´›Êœá´‡Ê€: {item.get('father_name','-')}\n"
            f"ðŸ“ž É´á´œá´Ê™á´‡Ê€: <code>{item.get('number','-')}</code>\n"
            f"ðŸ“± á´€ÊŸá´› É´á´: <code>{item.get('alt_number','-')}</code>\n"
            f"ðŸŒ á´„ÉªÊ€á´„ÊŸá´‡: {item.get('circle','-')}\n"
            f"ðŸ†” Éªá´…: {item.get('id','-')}\n"
            f"ðŸ“ á´€á´…á´…Ê€á´‡ss: {item.get('address','-')}\n"
            "â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€"
        )
        blocks.append(block)

    return "".join(blocks)


# ============ FORMAT AADHAAR INFO (12 digit) ============
def format_aadhaar_text(data: dict) -> str:
    if not data.get("status"):
        return "âŒ á´€á´€á´…Êœá´€á´€Ê€ É´á´á´› Ò“á´á´œÉ´á´… á´Ê€ ÉªÉ´á´ á´€ÊŸÉªá´… É´á´œá´Ê™á´‡Ê€"

    d = data.get("data", {}) or {}
    results = d.get("results", []) or []
    total = d.get("total_records", len(results))
    adhar = d.get("adhar") or data.get("adhar", "-")

    header = (
        "ðŸ†” <b>á´€á´€á´…Êœá´€á´€Ê€ ÉªÉ´Ò“á´Ê€á´á´€á´›Éªá´É´</b>\n"
        "â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”\n"
        f"ðŸ”¢ <b>á´€á´€á´…Êœá´€á´€Ê€:</b> <code>{adhar}</code>\n"
        f"ðŸ“Š <b>á´›á´á´›á´€ÊŸ Ê€á´‡á´„á´Ê€á´…s:</b> {total}\n"
        f"â±ï¸ <b>Ê€á´‡sá´˜á´É´sá´‡ á´›Éªá´á´‡:</b> {data.get('response_time','-')}\n"
        "â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”â”\n"
    )

    if not results:
        return header + "\nâŒ É´á´ Ê€á´‡á´„á´Ê€á´…s Ò“á´á´œÉ´á´…"

    blocks = [header]
    for item in results:
        num = item.get("record", "-")
        block = (
            f"\nðŸ”¹ <b>Ê€á´‡á´„á´Ê€á´… #{num}</b>\n"
            f"ðŸ‘¤ É´á´€á´á´‡: <b>{item.get('name','-')}</b>\n"
            f"ðŸ“ž á´á´Ê™ÉªÊŸá´‡: <code>{item.get('mobile','-')}</code>\n"
            f"ðŸŒ á´„ÉªÊ€á´„ÊŸá´‡: {item.get('circle','-')}\n"
            f"ðŸ†” Éªá´…: {item.get('id','-')}\n"
            f"ðŸ“ á´€á´…á´…Ê€á´‡ss: {item.get('address','-')}\n"
            "â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€"
        )
        blocks.append(block)

    return "".join(blocks)


# ============ COMMON SENDER (auto-split) ============
async def send_long_message(msg, formatted: str):
    LIMIT = 4000
    parts = [formatted[i:i + LIMIT] for i in range(0, len(formatted), LIMIT)]

    try:
        await msg.edit_text(
            parts[0],
            parse_mode="HTML",
            reply_markup=get_result_keyboard()
        )
        for part in parts[1:]:
            await msg.reply_text(
                part,
                parse_mode="HTML",
                reply_markup=get_result_keyboard()
            )
    except Exception as e:
        try:
            await msg.edit_text(formatted, reply_markup=get_result_keyboard())
        except Exception:
            await msg.reply_text(
                f"âŒ sá´‡É´á´… á´‡Ê€Ê€á´Ê€: {e}",
                reply_markup=get_result_keyboard()
            )


# ============ MAIN HANDLER (10 & 12 digit) ============
async def info_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip().replace(" ", "")

    if not text.isdigit():
        await update.message.reply_text(
            "âŒ á´˜ÊŸá´‡á´€sá´‡ sá´‡É´á´… á´€ á´ á´€ÊŸÉªá´… 10 á´Ê€ 12 á´…ÉªÉ¢Éªá´› É´á´œá´Ê™á´‡Ê€"
        )
        return

    # ---------- 10 DIGIT â†’ NUMBER INFO ----------
    if len(text) == 10:
        msg = await update.message.reply_text("ðŸ” sá´‡á´€Ê€á´„ÊœÉªÉ´É¢ É´á´œá´Ê™á´‡Ê€... á´˜ÊŸá´‡á´€sá´‡ á´¡á´€Éªá´›")
        try:
            res = requests.get(
                NUM_API,
                params={"num": text, "key": NUM_KEY},
                timeout=30
            )
            data = res.json()
        except Exception as e:
            await msg.edit_text(f"âŒ á´‡Ê€Ê€á´Ê€: {e}")
            return
        formatted = format_number_text(data)
        await send_long_message(msg, formatted)

    # ---------- 12 DIGIT â†’ AADHAAR INFO ----------
    elif len(text) == 12:
        msg = await update.message.reply_text("ðŸ” sá´‡á´€Ê€á´„ÊœÉªÉ´É¢ á´€á´€á´…Êœá´€á´€Ê€... á´˜ÊŸá´‡á´€sá´‡ á´¡á´€Éªá´›")
        try:
            res = requests.get(
                ADHAR_API,
                params={"adhar": text, "key": ADHAR_KEY},
                timeout=30
            )
            data = res.json()
        except Exception as e:
            await msg.edit_text(f"âŒ á´‡Ê€Ê€á´Ê€: {e}")
            return
        formatted = format_aadhaar_text(data)
        await send_long_message(msg, formatted)

    else:
        await update.message.reply_text(
            "âŒ ÉªÉ´á´ á´€ÊŸÉªá´… ÊŸá´‡É´É¢á´›Êœ!\n\n"
            "â€¢ 10 á´…ÉªÉ¢Éªá´› = É´á´œá´Ê™á´‡Ê€ ÉªÉ´Ò“á´\n"
            "â€¢ 12 á´…ÉªÉ¢Éªá´› = á´€á´€á´…Êœá´€á´€Ê€ ÉªÉ´Ò“á´"
        )


# ============ MAIN ============
def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, info_handler))

    # âœ… Custom startup message
    print("YOUR BOT STARTEDâœ…")
    print("SUBSCRIBE YOUTUBE - @RAJBOTS")
    print("JOIN TELEGRAM - @RAJBOTSOFC")

    app.run_polling()


import asyncio

if __name__ == "__main__":
  try:
    loop = asyncio.get_event_loop()
  except RuntimeError:
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

  if loop.is_closed():
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

  main()

