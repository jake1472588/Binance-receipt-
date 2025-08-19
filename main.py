import telebot
from PIL import Image, ImageDraw, ImageFont
from datetime import datetime

TOKEN = "YOUR_BOT_TOKEN"
bot = telebot.TeleBot(TOKEN)

def generate_receipt(time_str, amount):
    now = datetime.strptime(time_str, "%H:%M")
    malaysia_time = now.strftime("%Y-%m-%d %H:%M:%S")
    withdrawal_amount = amount + 1

    template = Image.open("template.png").convert("RGBA")
    draw = ImageDraw.Draw(template)

    font_big = ImageFont.truetype("arial.ttf", 60)
    font_medium = ImageFont.truetype("arial.ttf", 40)
    font_small = ImageFont.truetype("arial.ttf", 30)

    draw.text((50, 30), now.strftime("%H:%M"), font=font_small, fill="black")
    draw.text((200, 150), f"-{amount} USDT", font=font_big, fill="black")
    draw.text((200, 550), f"{withdrawal_amount} USDT", font=font_medium, fill="black")
    draw.text((200, 650), malaysia_time, font=font_medium, fill="black")

    output_path = f"receipt_{amount}.png"
    template.save(output_path)
    return output_path

@bot.message_handler(commands=['receipt'])
def send_receipt(message):
    try:
        text = message.text.replace("/receipt", "").strip()
        time_str, amount_str = text.split("/")
        time_str = time_str.strip()
        amount = int(amount_str.strip())

        img_path = generate_receipt(time_str, amount)
        with open(img_path, "rb") as img:
            bot.send_photo(message.chat.id, img)
    except Exception as e:
        bot.send_message(message.chat.id, f"Error: {e}\nUsage: /receipt 17:30 / 200")

bot.infinity_polling()
