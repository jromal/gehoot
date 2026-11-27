# Standard Libraries
import os
from typing import Dict
from functools import partial


# Kivy and KivyMD Libraries
from kivymd.app import MDApp
from kivymd.color_definitions import colors
from kivymd.uix.screen import MDScreen
from kivymd.uix.snackbar import Snackbar

from kivy.utils import get_color_from_hex
from kivy.core.audio import SoundLoader

from kivmob import KivMob, TestIds

# Import own modules, screens and widgets
from controller.gehoot_data import Data
from controller.classes import DatasetCard
from controller.classes import convert_font_size, translate

# # Global Variables for Colors (red, green and blue)
# COLOR_RED_LIGHT = get_color_from_hex(colors['Red']['500'])
# COLOR_RED_DARK = get_color_from_hex(colors['Red']['900'])
# COLOR_GREEN_LIGHT = get_color_from_hex(colors['Green']['500'])
# COLOR_GREEN_DARK = get_color_from_hex(colors['Green']['900'])
# COLOR_BLUE_LIGHT = get_color_from_hex(colors['Blue']['500'])
# COLOR_BLUE_DARK = get_color_from_hex(colors['Blue']['900'])



######################################################################
class SelectionScreen(MDScreen):
    """ The Selection screen """

    # value_dataset = ObjectProperty(None)
    # value_category = ObjectProperty(None)
    # value_game_mode = ObjectProperty(None)

    #----------------------------------------------------------------#
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.app = MDApp.get_running_app()

        # Get dataset data and create the dataset cards
        self.carousel =  self.ids.get('datasets_carousel')
        self.datasets = Data.DATASETS
        self.icons = Data.ICONS
        self.carousel.clear_widgets()
        for dataset, categories in self.datasets.items():
            # descriptions = Data.TRANSLATIONS.get(self.app.user_language)
            descriptions = translate(text='', all=True)
            card = DatasetCard(dataset=dataset, categories=categories, 
                               icons=self.icons, descriptions=descriptions, 
                               func=self.set_category)
            self.carousel.add_widget(card)

    #----------------------------------------------------------------#
    def on_pre_enter(self):

        # Initialize Selection Screen (main screen)
        self.set_sounds()
        self.initialize()

    #----------------------------------------------------------------#
    def initialize(self):

        self.game_modes = ['', '', '']
        self.game_mode_buttons = [None, None, None]
        self.game_mode_buttons = self.app.get_widget(widget=self, property='value_game_mode')
        self.set_category('', '')
        self.set_game_mode('')

    #----------------------------------------------------------------#
    def set_sounds(self):
        """ Set the sounds used in the game """

        self.sound_wrong = SoundLoader.load(os.path.join(self.app.folder, 'assets/audio/wrong.wav'))

    #----------------------------------------------------------------#
    def set_dataset(self, dataset):
        """ set the selected dataset """

        self.app.dataset = dataset

    #----------------------------------------------------------------#
    def set_category(self, dataset, category):
        """ Highlight  selected category """

        self.set_dataset(dataset)
        self.app.category = category
        widgets = self.app.get_widget(widget=self, property='value_category')
        try:
            for idx, widget in enumerate(widgets):
                if widget.value_category and widget.value_dataset:
                    if (self.app.category and self.app.dataset and 
                            self.app.category in widget.value_category and 
                            self.app.dataset in widget.value_dataset):
                        widget.bg_color = self.app.theme_cls.accent_dark
                        self.game_modes_per_category()
                    # elif idx == 0:
                    #     widget.bg_color = self.app.theme_cls.accent_dark
                    #     self.app.category = widget.value_category
                    else:
                        widget.bg_color = self.app.theme_cls.accent_color
                    # self.game_modes_per_category()
                    widget.opacity = 1
                    widget.disabled = False            
        except:
            pass
        
        return True

    #----------------------------------------------------------------#
    def game_modes_per_category(self):
        """ Set the game mode buttons depending on dataset """

        if self.app.category:
            self.game_modes = Data.GAME_MODES.get(self.app.category)
            try:
                for widget in self.game_mode_buttons:
                    mode = self.game_modes[widget.value_game_mode]
                    widget.text = translate(text=mode)
                    try: widget.font_style = convert_font_size(font=16, limit=12, text=widget.text+'----')
                    except: pass    # keep default font style definition                    
                    widget.icon = self.icons.get(mode)
                    if mode:
                        widget.opacity = 1
                        widget.disabled = False   
                    else:
                        widget.opacity = 0.1
                        widget.bg_color = self.app.theme_cls.accent_color
                        widget.disabled = True 
                self.set_game_mode(0)
            except:
                pass

    #----------------------------------------------------------------#
    def set_game_mode(self, mode_nr=0):
        """ Highlight selected game mode """
        
        for idx in range(3):
            try: 
                widget = self.game_mode_buttons[idx]
                if widget.value_game_mode == mode_nr:
                    # widget.md_bg_color = COLOR_BLUE_DARK
                    widget.md_bg_color = self.app.theme_cls.accent_dark
                    self.app.game_mode = self.game_modes[mode_nr]
                else:
                    # widget.md_bg_color = COLOR_BLUE_LIGHT
                    widget.md_bg_color = self.app.theme_cls.accent_color
            except:
                pass

    #----------------------------------------------------------------#
    def play_game(self):
        """ Play the game: start or continue """

        if ( not self.app.dataset or not self.app.category 
             or not self.app.game_mode) and not self.app.playing_game:
            self.snackbar = Snackbar(
                        text=f'{translate("pl_sel_game")}',
                        duration=1.0)
            self.snackbar.open()
            self.initialize()
        else:
            self.app.screen_manager.current = 'play_game_screen'
            self.app.ads.new_banner(self.app.ADS_BANNER, top_pos=False)
            self.app.ads.request_banner()
            self.app.ads.show_banner()



