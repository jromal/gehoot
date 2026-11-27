from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.label import MDLabel


# ######################################################################
# class LanguageLabel(MDLabel):
#     def __init__(self, **kwargs):
#         super().__init__(**kwargs)
#         self.app = MDApp.get_running_app()

#     def on_touch_down(self, touch):
#         if self.collide_point(*touch.pos):
#             pass            

######################################################################
class UserDataScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.app = MDApp.get_running_app()
        self.language = ''
        self.user_name = ''

    #----------------------------------------------------------------#
    def on_kv_post(self, base_widget):
        pass
        # self.app = MDApp.get_running_app()
        # self.user_name = self.app.user_name
        # self.ids.user_name_input.text = self.user_name
        # self.language = self.app.user_language

    #----------------------------------------------------------------#
    def set_language(self, language):
        self.language = language

    #----------------------------------------------------------------#
    def save_user_data(self):

        # Get and update the user name from input
        self.user_name = self.ids.user_name_input.text
        if self.user_name:
            self.app.config.set("User", "user_name", self.user_name)
        # Update the language from clicked flag
        if self.language:
            self.app.config.set("User", "language", self.language)
        
        # Update the data (on config file and reload)
        self.app.config.write()
        self.app.set_value_from_config()
        self.parent.current = "user_data_screen"

