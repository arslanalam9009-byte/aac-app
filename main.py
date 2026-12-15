from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label

WORDS = [
    ("🍔 Mujhe Bhook Hai", "Mujhe Bhook Hai"),
    ("💧 Pani Chahiye", "Pani Chahiye"),
    ("🚽 Washroom", "Washroom Jana Hai"),
    ("😊 Khush Hoon", "Main Khush Hoon"),
    ("😢 Dard Hai", "Mujhe Dard Hai"),
    ("🏠 Ghar Jana Hai", "Ghar Jana Hai"),
    ("👋 Salam", "Assalam O Alaikum"),
    ("❤️ Shukriya", "Shukriya"),
    ("🆘 Madad", "Madad Chahiye"),
]

class AACApp(App):
    def build(self):
        main = BoxLayout(orientation='vertical', padding=10, spacing=10)
        self.label = Label(text='Kya Chahiye? Dabao', font_size='24sp', size_hint_y=0.2)
        main.add_widget(self.label)
        grid = GridLayout(cols=2, spacing=10)
        for emoji_text, speak_text in WORDS:
            btn = Button(text=emoji_text, font_size='20sp')
            btn.bind(on_press=lambda x, t=speak_text: self.say(t))
            grid.add_widget(btn)
        main.add_widget(grid)
        return main

    def say(self, text):
        self.label.text = text
        try:
            from plyer import tts
            tts.speak(text)
        except:
            pass

AACApp().run()
