import os
import webbrowser
import platform
import google.generativeai as genai
from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.image import Image
from gtts import gTTS

# ==========================================
# 1. AI CONFIGURATION (Maya & Veer Brain)
# ==========================================
API_KEY = "AIzaSyC4CO-2l6gi6Doq8Sw643deFcMOrM-oXWM"
genai.configure(api_key=API_KEY)

# Bilingual (Hindi+English) Instructions
instruction = (
    "Tumhara naam VEER aur MAYA hai. Tum dono 3D avatars ho. "
    "Tumhe Hindi aur English dono bhashao mein baat karni hai. "
    "User ko Black Scorpio dilwana aur flight/train tickets book karna tumhara maqsad hai."
)
model = genai.GenerativeModel('gemini-1.5-flash', system_instruction=instruction)

# ==========================================
# 2. MAIN 3D APP INTERFACE
# ==========================================
class MayaVeerProApp(App):
    def build(self):
        # Auto-Permission for Android (OnePlus/Samsung/Vivo etc.)
        self.request_auto_permissions()
        
        layout = FloatLayout()

        # 3. 3D Display Area
        # Note: 'avatar.png' aapki 3D image file ka naam hona chahiye
        self.avatar = Image(source='avatar.png', pos_hint={'center_x': 0.5, 'center_y': 0.65})
        layout.add_widget(self.avatar)

        # 4. Message Screen
        self.label = Label(
            text="[Maya & Veer]: Namaste Boss!\nHum dono 3D mein taiyar hain.",
            size_hint=(1, 0.2), pos_hint={'center_x': 0.5, 'center_y': 0.4},
            halign="center", font_size='18sp'
        )
        layout.add_widget(self.label)

        # 5. Buttons (Bilingual Voice & Control)
        # Maya Hindi Button
        btn_maya = Button(
            text="Maya (Hindi)", size_hint=(0.4, 0.1),
            pos_hint={'x': 0.05, 'y': 0.1}, background_color=(1, 0.4, 0.6, 1)
        )
        btn_maya.bind(on_press=lambda x: self.ai_chat("Scorpio business plan aur tickets", "hi"))
        
        # Veer English Button
        btn_veer = Button(
            text="Veer (English)", size_hint=(0.4, 0.1),
            pos_hint={'x': 0.55, 'y': 0.1}, background_color=(0, 0.6, 1, 1)
        )
        btn_veer.bind(on_press=lambda x: self.ai_chat("Check flight tickets to Mumbai", "en"))

        layout.add_widget(btn_maya)
        layout.add_widget(btn_veer)

        return layout

    # ==========================================
    # 6. AUTO-PERMISSION SYSTEM
    # ==========================================
    def request_auto_permissions(self):
        if platform.system() == 'Android' or os.name == 'posix':
            try:
                from android.permissions import request_permissions, Permission
                request_permissions([
                    Permission.CAMERA, 
                    Permission.RECORD_AUDIO, 
                    Permission.WRITE_EXTERNAL_STORAGE
                ])
                print("Permissions requested successfully!")
            except:
                print("Skipping Permissions: Not running on Android device.")

    # ==========================================
    # 7. AI BRAIN & VOICE LOGIC
    # ==========================================
    def ai_chat(self, user_text, lang):
        try:
            # AI Response
            chat = model.start_chat(history=[])
            response = chat.send_message(user_text)
            reply = response.text
            
            # Update UI
            self.label.text = f"AI: {reply[:100]}..."
            
            # Generate Voice (Hindi or English)
            tts = gTTS(text=reply, lang=lang)
            tts.save("response.mp3")
            
            # Universal Command Check (Flashlight/Tickets)
            if "flashlight" in user_text.lower():
                os.system("am start -a android.settings.SETTINGS")
            elif "ticket" in user_text.lower() or "flight" in user_text.lower():
                webbrowser.open(f"https://www.google.com/search?q={user_text}")

            print(f"MAYA/VEER says: {reply}")
            
        except Exception as e:
            self.label.text = "Error: Check Internet or API Key"
            print(f"Error: {e}")

if __name__ == "__main__":
    MayaVeerProApp().run()

