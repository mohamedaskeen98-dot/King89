from atproto import Client
import os

# Bluesky கணக்கு விபரங்கள்
BLUESKY_USERNAME = "your_username.bsky.social"
BLUESKY_PASSWORD = "your_app_password"

def login_and_post():
    client = Client()
    try:
        # லாகின் செய்தல்
        client.login(BLUESKY_USERNAME, BLUESKY_PASSWORD)
        print("Bluesky கணக்கில் வெற்றிகரமாக நுழைந்துவிட்டது!")
        
        # ஒரு எளிய டெக்ஸ்ட் போஸ்ட் போடுதல்
        text_content = "வணக்கம்! இது எனது புதிய ஆட்டோமேஷன் பாட் மூலம் பதிவிடப்பட்டது. 🚀"
        post = client.send_post(text_content)
        print("போஸ்ட் வெற்றிகரமாகப் பகிரப்பட்டது!")
        
    except Exception as e:
        print(f"பிழை ஏற்பட்டுள்ளது: {e}")

if __name__ == "__main__":
    login_and_post()

