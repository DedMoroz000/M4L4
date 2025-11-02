import telebot
import os
import unicodedata
import sqlite3
from config import *
from telebot import TeleBot

bot = TeleBot(TOKEN)

@bot.message_handler(['start'])
def start(message):
    bot.send_message(message.chat.id, 'Здраствуй путник я бот который раскажет о мобах в minecraft для этого надо написать /mob (мог не всех добавить  / с большой буквы)')

def get_damage(name):
    conn = sqlite3.connect('proekt.db')
    cur = conn.cursor()
    cur.execute("""
        SELECT damage 
        FROM ataka 
        JOIN characters ON ataka.character_id = characters.id
        WHERE characters.name = ? COLLATE NOCASE
    """, (name,))
    row = cur.fetchone()
    conn.close()
    return row[0] if row else None

@bot.message_handler(commands=['mob'])
def mob_info(message):
    parts = message.text.split(maxsplit=1)
    if len(parts) < 2:
        bot.reply_to(message, "Напиши имя моба: /mob зомби")
        return
    mob = parts[1]
    dmg = get_damage(mob)
    if dmg:
        bot.reply_to(message, f"💥 {mob} наносит {dmg} урона!")
    else:
        bot.reply_to(message, f"Моб '{mob}' не найден.")

bot.polling()
