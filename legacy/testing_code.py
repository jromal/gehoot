# Import the necessary classes
from kivymd.app import MDApp
from kivy.lang import Builder
from kivy.uix.screenmanager import Screen
from kivymd.uix.textfield import MDTextField
from kivymd.uix.button import MDFlatButton

# Define the screen layout in Kivy language
KV = """
Screen:
    MDRectangleFlatButton:
        text: "Country 1"
        pos_hint: {"center_x": 0.25, "center_y": 0.5}
        on_release: root.button_pressed("Country 1")
    MDRectangleFlatButton:
        text: "Country 2"
        pos_hint: {"center_x": 0.5, "center_y": 0.5}
        on_release: root.button_pressed("Country 2")
    MDRectangleFlatButton:
        text: "Country 3"
        pos_hint: {"center_x": 0.75, "center_y": 0.5}
        on_release: root.button_pressed("Country 3")
    MDRectangleFlatButton:
        text: "Country 4"
        pos_hint: {"center_x": 0.5, "center_y": 0.3}
        on_release: root.button_pressed("Country 4")
    MDTextField:
        hint_text: "Enter your name"
        pos_hint: {"center_x": 0.5, "center_y": 0.7}
"""


# Create the screen class
class CountryScreen(Screen):
    def button_pressed(self, country):
        # Do something when a button is pressed
        print(f"Button for {country} pressed")


# Create the App class
class MyApp(MDApp):
    def build(self):
        # Load the screen layout
        Builder.load_string(KV)
        return CountryScreen()


# Run the app
if __name__ == "__main__":
    MyApp().run()
