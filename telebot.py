import telebot
import yt_dlp
import os

# --- CONFIGURATION ---
# Replace the string below with the Token you got from @BotFather
import os
# This looks for a "Secret" named BOT_TOKEN on the server
API_TOKEN = os.getenv('BOT_TOKEN')

# Increase timeouts to 5 minutes (300 seconds) 
# to give your slow upload more time to finish.
apihelper.CONNECT_TIMEOUT = 300
apihelper.READ_TIMEOUT = 300


bot = telebot.TeleBot(API_TOKEN)

# This function handles the actual downloading logic
def download_from_url(url):
    # These options tell yt-dlp how to save the file
    ydl_opts = {
        'format': 'best',
        'outtmpl': 'video_download.mp4', # The name of the temporary file
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
    
    return 'video_download.mp4'

# This tells the bot what to do when it receives any message
@bot.message_handler(func=lambda message: True)
def process_video_request(message):
    url = message.text
    chat_id = message.chat.id
    
    # Check if the message looks like a link
    if "http" in url:
        sent_message = bot.reply_to(message, "Process started... Please wait ⏳")
        
        try:
            # Step 1: Download to your laptop
            filename = download_from_url(url)
            
            # Step 2: Send the file to your Telegram chat
            with open(filename, 'rb') as video_file:
                bot.send_video(chat_id, video_file)
            
            # Step 3: Delete the file from your laptop to save space
            os.remove(filename)
            bot.delete_message(chat_id, sent_message.message_id)
            
        except Exception as e:
            bot.reply_to(message, f"Oops! Something went wrong: {e}")
    else:
        bot.reply_to(message, "Please send me a valid video link!")

# Start the bot so it stays listening
print("Bot is now listening for links...")
bot.infinity_polling()