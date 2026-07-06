from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.image import Image
from kivy.uix.button import Button
from kivy.uix.progressbar import ProgressBar
from kivy.uix.label import Label
from kivy.clock import Clock
from plyer import audio  # 
import os

class TalkingPetGame(FloatLayout):
    def __init__(self, **kwargs):
        super(TalkingPetGame, self).__init__(**kwargs)
        
        # 
        self.pet_state = "idle"  # "idle", "listening", "talking", "chewing"
        self.hunger = 100.0
        self.chew_time_left = 0.0
        
        # 
        # 
        self.audio_path = os.path.join(App.get_running_app().user_data_dir, "pet_voice.3gp")
        
        # 1. 
        # 2. 
        self.pet_image = Image(
            source="pet_idle.png",
            size_hint=(0.6, 0.6),
            pos_hint={"center_x": 0.5, "center_y": 0.6}
        )
        self.add_widget(self.pet_image)
        
        # 3. 
        self.status_label = Label(
            text="Pressione talk para falar!",
            font_size="18sp",
            color=(0.2, 0.2, 0.2, 1),
            size_hint=(1, 0.1),
            pos_hint={"center_x": 0.5, "center_y": 0.9}
        )
        self.add_widget(self.status_label)
        
        # 4. 
        self.hunger_bar = ProgressBar(
            max=100,
            value=self.hunger,
            size_hint=(0.8, 0.05),
            pos_hint={"center_x": 0.5, "center_y": 0.25}
        )
        self.add_widget(self.hunger_bar)
        
        # 5. 
        button_layout = BoxLayout(
            orientation="horizontal",
            spacing=20,
            size_hint=(0.9, 0.1),
            pos_hint={"center_x": 0.5, "center_y": 0.1}
        )
        
        self.talk_btn = Button(text="TALK", background_color=(0.2, 0.6, 0.8, 1))
        self.talk_btn.bind(on_press=self.handle_talk)
        
        self.feed_btn = Button(text="FEED", background_color=(0.2, 0.8, 0.4, 1))
        self.feed_btn.bind(on_press=self.handle_feed)
        
        button_layout.add_widget(self.talk_btn)
        button_layout.add_widget(self.feed_btn)
        self.add_widget(button_layout)
        
        # 
        Clock.schedule_interval(self.game_update, 1.0 / 60.0)

    def game_update(self, dt):
        # 
        if self.hunger > 0:
            self.hunger -= 0.05  #
            self.hunger_bar.value = self.hunger
            
        #
        if self.pet_state == "chewing":
            self.chew_time_left -= dt
            if self.chew_time_left <= 0:
                self.set_pet_state("idle")

    def set_pet_state(self, new_state):
        self.pet_state = new_state
        if new_state == "idle":
            self.pet_image.source = "pet_idle.png"
            self.status_label.text = "Pressione talk para falar!"
        elif new_state == "listening":
            self.pet_image.source = "pet_listening.png"
            self.status_label.text = "escutando... Pressione talk novamente para parar!"
        elif new_state == "talking":
            self.pet_image.source = "pet_talking.png"
            self.status_label.text = "Squeak! Squeak!"
        elif new_state == "chewing":
            self.pet_image.source = "pet_chewing.png"
            self.status_label.text = "Nom nom nom..."

    def handle_talk(self, instance):
        if self.pet_state == "idle":
            self.set_pet_state("listening")
            try:
                audio.start_recording(self.audio_path)
            except Exception:
                self.status_label.text = "desktop.ini"
                
        elif self.pet_state == "listening":
            self.set_pet_state("talking")
            try:
                audio.stop_recording()
                #
                audio.start_playback(self.audio_path)
                # 
                Clock.schedule_once(lambda dt: self.set_pet_state("idle"), 2.0)
            except Exception:
                self.set_pet_state("idle")

    def handle_feed(self, instance):
        if self.pet_state in ["idle", "chewing"]:
            self.hunger = min(100, self.hunger + 20)
            self.hunger_bar.value = self.hunger
            self.set_pet_state("chewing")
            self.chew_time_left = 1.0  # Chew

class PetMobileApp(App):
    def build(self):
        return TalkingPetGame()

if __name__ == "__main__":
    PetMobileApp().run()
