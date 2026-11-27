""" Gehoot main program """
__version__ = "0.74.0"

# Global settings
from kivy.core.window import Window
# Window.size = (600, 960)
# Window.size = (480, 720)

# Standard Libraries
import os.path
from distutils.util import strtobool
from functools import partial

# Kivy and kivymd libraries
from kivymd.app import MDApp
from kivymd.uix.dialog import MDDialog
from kivymd.uix.button import MDFlatButton, MDRoundFlatButton, MDFillRoundFlatButton
from kivymd.icon_definitions import md_icons
from kivy.lang import Builder
from kivy.config import Config, ConfigParser
from kivmob import KivMob, TestIds

# Import own modules, screens and widgets
from controller.homescreen import HomeScreen
from controller.selectionscreen import SelectionScreen
from controller.playgamescreen import PlayGameScreen
from controller.settingsscreen import SettingsScreen
from controller.userdatascreen import UserDataScreen
from controller.classes import ListIcon
from controller.classes import translate
from controller.gehoot_data import Data

# Set Default Font to BitterPro
Config.setdefault('kivy', 'default_font', ['BitterPro', 
                    'assets/fonts/BitterPro-Regular.ttf', 
                    'assets/fonts/BitterPro-Italic.ttf',
                    'assets/fonts/BitterPro-Bold.ttf', 
                    'assets/fonts/BitterPro-BoldItalic.ttf'])
# Config.setdefault('kivy', 'default_font', 'materialdesignicons-webfont')

# Do not exit automatically with ESC (managed by key_handler)
Config.set('kivy', 'exit_on_escape', '0')


######################################################################
class Gehoot(MDApp):
    """ Main application: Gehoot """

    # Google AbMob codes for Gehoot and 
    # USer: javier.romera.maldonado@gmail.com
    ADS_PUBLISHER_ID = 'pub-3259336884252896'
    ADS_APP = 'ca-app-pub-3259336884252896~1524791273'
    ADS_BANNER = 'ca-app-pub-3259336884252896/7519369892'
    ADS_INTERSTITIAL = 'ca-app-pub-3259336884252896/6254373773'

    #----------------------------------------------------------------#
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # Global variables for the game
        self.folder = os.path.dirname(os.path.abspath(__file__))
        self.dataset = ''           # Selected Dataset
        self.category = ''          # Selected Category
        self.game_mode = ''         # Selected Game Mode
        self.playing_game = False   # Playing the game (boolean)
        self.asking_popup = False   # Asking a popup question

        # Bind key presses for ESC (Android back button)
        Window.bind(on_keyboard=self.key_handler)

        # Googel AbMob object with KivMob (for the moment eith test ID)
        self.ads = KivMob(TestIds.APP)


    #----------------------------------------------------------------#
    def build_config(self, config):
        """ Set the default configguration values """
        
        config.adddefaultsection('User')
        config.setdefaults('User', {'user_name': 'Gehootist'})
        config.setdefaults('User', {'language': 'EN'})
        
        config.adddefaultsection('Game')
        config.setdefaults('Game', {'theme': "Teal,Blue,Light"})
        config.setdefaults('Game', {'font_scale': 5})
        config.setdefaults('Game', {'nr_questions': 10})
        config.setdefaults('Game', {'reverse_mode': False})
        # config.setdefaults('Game', {'show_answers_data': False})
        config.setdefaults('Game', {'conversion_activation': False})
        config.setdefaults('Game', {'convert_to_flag': False})
        config.setdefaults('Game', {'convert_to_silhouette': False})

    #----------------------------------------------------------------#
    def build(self):
        """ Constructor """

        # Read config and set screen
        self.set_value_from_config()
        self.title = "Geo Mega Quiz"
        self.theme_cls.accent_dark_hue = '900'
        # self.theme_cls.set_colors("Teal", "500", "200", "700",  
        #                             "Blue", "500", "200", "900")

        # Screens dictionary: (id, name, icon) with local language
        self.list_screen = {
            SelectionScreen: ("selection_screen", translate("Selection"), "selection"),
            # HomeScreen: ("home_screen", translate("home"), "home"),
            PlayGameScreen: ("play_game_screen", translate("play_game"), "animation-play"),
            UserDataScreen: ("user_data_screen", translate("user_data"), "account"),
            SettingsScreen: ("settings_screen", translate("settings"), "application-settings")
        }

        # Load and return main screen (a NavigationLayout)
        self.GUI = Builder.load_file("main.kv")
        return self.GUI

    #----------------------------------------------------------------#
    def set_value_from_config(self):
        """ Read configuration file 'gehoot.ini' and set values """        
      
        # self.config.read(f"{self.user_data_dir}/gehoot.ini")
        self.config.read(f"{self.folder}/gehoot.ini")
        self.user_language = self.config.get("User", "language")
        self.user_name = self.config.get("User", "user_name")

        self.theme = self.config.get("Game", "theme").split(',')
        self.theme_cls.primary_palette = self.theme[0]
        self.theme_cls.accent_palette = self.theme[1]
        self.theme_cls.theme_style = self.theme[2]
        self.font_scale = int(self.config.get("Game", "font_scale"))
        self.nr_questions = int(self.config.get("Game", "nr_questions"))
        self.reverse_mode = bool(strtobool(self.config.get("Game", "reverse_mode")))
        # self.show_answers_data = bool(strtobool(self.config.get("Game", "show_answers_data")))
        self.conversion_activation = bool(strtobool(self.config.get("Game", "conversion_activation")))
        self.convert_to_flag = bool(strtobool(self.config.get("Game", "convert_to_flag")))
        self.convert_to_silhouette = bool(strtobool(self.config.get("Game", "convert_to_silhouette")))

    #----------------------------------------------------------------#
    def on_start(self):

        # Add the entries on the Navigation Layout
        self.screen_manager = self.root.ids.screen_manager
        self.nav_drawer = self.root.ids.nav_drawer
        self.nav_list = self.root.ids.nav_list
        for screen, details in self.list_screen.items():
            identification, text, icon = details
            kv_file = identification.replace("_", "")
            Builder.load_file(os.path.join(self.folder, f"view/{kv_file}.kv"))
            self.screen_manager.add_widget(screen(name=identification))
            self.nav_list.add_widget(ListIcon(text=text, icon=icon,   
                    on_release=partial(self.button_list_actions, text, identification)))

    #----------------------------------------------------------------#
    def show_ad(self):
        self.ads.new_interstitial(self.ADS_INTERSTITIAL)
        self.ads.request_interstitial()
        self.ads.is_interstitial_loaded()
        self.ads.show_interstitial()

    #----------------------------------------------------------------#
    def on_resume(self):
        self.ads.request_interstitial()

    #----------------------------------------------------------------#
    def on_pre_enter(self): 
        self.show_ad()

    #----------------------------------------------------------------#
    def button_list_actions(self, title, identification):
        self.title = title
        self.screen_manager.current = identification
        self.root.ids.nav_drawer.set_state()

    #----------------------------------------------------------------#
    def key_handler(self, window, keycode1, keycode2, text, modifiers):        
        """ Capture keys pressed (for ESC) """
        if keycode1 == 27 or keycode1 == 1001:
            self.callback_exit()

    #----------------------------------------------------------------#
    def callback_settings(self):
        self.screen_manager.current = 'settings_screen'

    #----------------------------------------------------------------#
    def callback_play(self):
        self.screen_manager.current = 'play_game_screen'

    #----------------------------------------------------------------#
    def callback_exit(self, *args):
        """ Exit: go to selection screen or exit the application """

        if not self.asking_popup:

            if self.playing_game:
                self.cancel_game_dialog = MDDialog(
                        title=translate("ask_cancel_game"),
                        size_hint=[.6, .3], auto_dismiss=False,
                        buttons=[
                            MDFillRoundFlatButton(
                                    text=translate("NO"), 
                                    on_release=lambda *args:self.cancel_game_callback("NO",*args)),
                            MDFillRoundFlatButton(
                                    text=translate("YES"), 
                                    on_release=lambda *args:self.cancel_game_callback("YES",*args)) ] )
                self.cancel_game_dialog.open()
                self.asking_popup = True
                return

            if not self.screen_manager.current == 'selection_screen':
                self.screen_manager.current = 'selection_screen'
            else:
                self.exit_app_dialog = MDDialog(
                        title=translate("ask_exit_app"),
                        text=translate("ask_exit_app_detail"),
                        opposite_colors=True,
                        size_hint=[.6, .3], auto_dismiss=False,
                        buttons=[
                            MDFillRoundFlatButton(
                                    text=translate("NO"), 
                                    on_release=lambda *args:self.cancel_app_callback("NO",*args)),
                            MDFillRoundFlatButton(
                                    text=translate("YES"), 
                                    on_release=lambda *args:self.cancel_app_callback("YES",*args)) ] )
                self.exit_app_dialog.open()
                self.asking_popup = True

    #----------------------------------------------------------------#
    def cancel_game_callback(self, selection, *args):
        self.cancel_game_dialog.dismiss(force=True)
        self.asking_popup = False 
        if selection == "YES":
            self.playing_game = False
            self.screen_manager.current = 'selection_screen'

    #----------------------------------------------------------------#
    def cancel_app_callback(self, selection, *args):
        self.exit_app_dialog.dismiss(force=True)
        self.asking_popup = False 
        if selection == "YES":
            MDApp.stop(self)
        else:
            self.screen_manager.current = 'selection_screen'

    #----------------------------------------------------------------#
    def get_widget(self, widget=None, property='', loopback=True):
        """ Get a widget by the name - walk through all widgets """

        # Set variables for screens
        widget = widget if widget is not None else self
        categories = []
        for widget in widget.walk(loopback=loopback):
            if hasattr(widget, property):
                categories.append(widget)
        return categories


######################################################################
if __name__ in ('__main__', '__android__'):
    app = Gehoot()
    import bugs
    bugs.fixBugs()    
    app.run()
