# Standard Libraries
import sys
import os.path

# Kivy and KivyMD Libraries
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.color_definitions import colors
from kivymd.uix.dialog import MDDialog
from kivymd.uix.button import MDFlatButton, MDRoundFlatButton, MDFillRoundFlatButton
from kivy.utils import get_color_from_hex
from kivy.core.audio import SoundLoader
from kivy.clock import Clock
from kivy.properties import ObjectProperty

# Import own screens and widgets
from controller.gehoot_data import Data
from controller.gehoot_logic import Player, Game
from controller.classes import convert_font_size, translate

# Global Variables for Colors (red, green and blue)
COLOR_RED_LIGHT = get_color_from_hex(colors['Red']['500'])
COLOR_RED_DARK = get_color_from_hex(colors['Red']['900'])
COLOR_GREEN_LIGHT = get_color_from_hex(colors['Green']['500'])
COLOR_GREEN_DARK = get_color_from_hex(colors['Green']['900'])
COLOR_BLUE_LIGHT = get_color_from_hex(colors['Blue']['500'])
COLOR_BLUE_DARK = get_color_from_hex(colors['Blue']['900'])


######################################################################
class PlayGameStandardScreen(MDScreen):
    """ The Game screen """
    
    #----------------------------------------------------------------#
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.app = MDApp.get_running_app()

        # Initialization of objects
        self.set_sounds()

        # # Initialize game and player objects
        # self.game = Game()
        # self.player = Player(name='Player #1')

    # def on_enter(self):
    #     """ when entering the screen """

    #     # Initialization of objects
    #     self.scr = self.parent.parent
    #     self.set_sounds()


    #----------------------------------------------------------------#
    def back_click(self, window, key, *kargs):
        if key == 27:
            self.app.callback_exit()

    #----------------------------------------------------------------#
    def set_sounds(self):
        """ Set the sounds used in the game """

        self.sound_start = SoundLoader.load(os.path.join(self.app.folder, 'assets/audio/start.wav'))
        self.sound_ok = SoundLoader.load(os.path.join(self.app.folder, 'assets/audio/ok.wav'))
        self.sound_wrong = SoundLoader.load(os.path.join(self.app.folder, 'assets/audio/wrong.wav'))
        self.sound_good = SoundLoader.load(os.path.join(self.app.folder, 'assets/audio/good.wav'))

    #----------------------------------------------------------------#
    def set_initial_question(self):
        """ Set the first question """

        # Initialization of objects and variables
        self.scr = self.parent.parent
        self.current_question = 0
        self.question = []
        self.answers = []
        self.answer = ''
        self.status = 'Waiting'
        self.ids.show_answers_button.disabled = True

        # Set Title
        # widget_text = f'{translate(self.app.category)} - {translate(self.app.game_mode)}'
        widget = self.ids.get('button_game_title')
        widget.text = f'{translate(self.app.category)} - {translate(self.app.game_mode)}'
        # widget.icon = f'assets/images/{self.app.category}.png'
        widget.icon = os.path.join(self.app.folder, Data.ICONS.get(self.app.category))
        try: widget.font_style = convert_font_size(font=24, limit=20, text=widget.text)
        except: pass    # keep default font style definition

        # Set Game data and Mode
        if self.scr.game_data and self.app.game_mode:
            self.scr.game.set_data(data=self.scr.game_data, 
                               data_config=self.scr.game_data_config)
            self.scr.game.set_game_mode(mode=self.app.game_mode)
        
        # Get the first questions
        self.scr.game.get_questions()
        self.question, self.answers = self.scr.game.fetch_question(reset=True, 
                            reversed=self.app.reverse_mode)

        # Set first question on screen
        if self.question or self.answers:
            self.sound_start.play()
            self.set_question()

    #----------------------------------------------------------------#
    def set_question(self):
        """ set one question on the screen """

        try:
            self.status = 'Waiting'
            self.current_question = self.question[0]
            widget = self.ids.get('label_question')
            widget.text = f'{self.question[0]+1} / {self.scr.game.nr_questions}' 
            try: widget.font_style = convert_font_size(font=24, limit=7, text=widget.text)
            except: pass    # keep default font style definition
            widget = self.ids.get('question_button')
            self.scr.get_code(widget=widget, code=self.question[1], limit=30, def_font=24)
            self.scr.answer_opacity = 1
            for idx, answer in enumerate(self.answers):
                widget = self.ids.get(f'answer_button_{idx}')
                widget.opacity = 1
                self.scr.get_code(widget=widget, code=[answer], limit=15, def_font=24)
                # widget.md_bg_color[:3] = COLOR_BLUE_LIGHT[:3]
                widget.md_bg_color[:3] = self.app.theme_cls.accent_color[:3]
                widget.disabled = False
            widget = self.ids.get('label_results')
            label_text = f'{self.scr.game.nr_correct} / {self.scr.game.current_question}'
            widget.text = label_text
            try: widget.font_style = convert_font_size(font=24, limit=7, text=widget.text)
            except: pass    # keep default font style definition
        except Exception:
            pass

    #----------------------------------------------------------------#
    def set_answer(self, answer):
        """ set one answer on the screen """
        
        if self.status[:7] == 'Waiting':
            self.answer = answer
            for idx in range(self.scr.game.nr_options):
                widget = self.ids.get(f'answer_button_{idx}')
                try:
                    if answer == idx: 
                        # widget.md_bg_color = COLOR_BLUE_DARK
                        widget.md_bg_color = self.app.theme_cls.accent_dark
                        # widget.opacity = self.scr.answer_opacity
                    else:
                        if widget.opacity > 0.1:    # Deactivated level
                            if not self.scr.answer_opacity:
                                if self.app.theme_cls.theme_style == 'Light':
                                    widget.md_bg_color[:3] = self.app.theme_cls.bg_light[:3]
                                elif self.app.theme_cls.theme_style == 'Dark':
                                    widget.md_bg_color[:3] = self.app.theme_cls.bg_dark[:3]
                            # widget.md_bg_color[:3] = COLOR_BLUE_LIGHT[:3]
                            else:
                                widget.md_bg_color = self.app.theme_cls.accent_color
                            # .append(self.scr.answer_opacity)

                except Exception:
                    widget.opacity = 0
                    widget.disabled = True            

    #----------------------------------------------------------------#
    def confirm_answer(self):
        """ confirm answer and check if it is right """
        
        if self.status[:7] == 'Waiting':
            if not self.answer == '':
                self.status = 'Confirmed'
                right_answer = self.scr.game.check_answer(self.answer)
                label_text = f'{self.scr.game.nr_correct} / {self.scr.game.current_question}'
                widget = self.ids.get('label_results')
                widget.text = label_text
                try: widget.font_style = convert_font_size(font=24, limit=7, text=widget.text)
                except: pass    # keep default font style definition
                for idx in range(self.scr.game.nr_options):
                    widget = self.ids.get(f'answer_button_{idx}')
                    try:
                        if idx == right_answer:
                            if idx == self.answer:
                                widget.md_bg_color = COLOR_GREEN_DARK
                                if self.scr.game.current_answer: 
                                    self.status = 'Waiting_Sort'
                                    widget.disable = True
                                    if widget.opacity: 
                                        widget.opacity = 0.1
                                    if self.scr.game.current_ok:
                                        self.sound_good.play()
                                        self.ids.show_answers_button.disabled = False
                                        self.status = 'Confirmed'
                                    else: 
                                        self.sound_ok.play()    
                                else:
                                    self.sound_ok.play()
                                    self.ids.show_answers_button.disabled = False
                            else:
                                widget.md_bg_color = COLOR_GREEN_LIGHT
                        else:
                            if idx == self.answer:
                                    widget.md_bg_color = COLOR_RED_DARK
                                    self.sound_wrong.play()
                                    self.ids.show_answers_button.disabled = False
                    except Exception:
                        pass
                self.answer = ''
        else:
            # Get a new question if not last
            self.ids.show_answers_button.disabled = True
            if ((self.scr.game.current_question < self.scr.game.nr_questions) and 
                    not self.scr.game.current_answer):
                self.question, self.answers = self.scr.game.fetch_question(reversed=self.app.reverse_mode)
                self.set_question()
            else:
                if self.sound_start: self.sound_start.play()
                self.show_results()


    #----------------------------------------------------------------#
    def show_answers_data(self):
        """ Show a popup with answer values """

        answer_text = '\n'
        for answer in self.scr.game.answers[self.current_question]:
            answer_text += '* ' + self.scr._get_code_text(answer[1], 100) + '   -     ' + \
                           self.scr._get_code_text(self.scr.game.format(answer[2]), 100) + '\n\n'
        answer_text += '\n\n'
        self.show_answer_dialog = MDDialog(
                title=translate(f'{translate("answer_data")}:'),
                text=answer_text,
                size_hint=[.9, .9], auto_dismiss=False,
                buttons=[
                    MDFillRoundFlatButton(
                            text=translate("OK"), 
                            on_release=self.dialog_close ),])
        self.show_answer_dialog.open()

    #----------------------------------------------------------------#
    def dialog_close(self, widget):
        """ Close the dialog for answer values and fetch a new question """

        widget.parent.parent.parent.parent.dismiss()
        # self.show_answer_dialog.dismiss()

    #----------------------------------------------------------------#
    def show_results(self):
        """ Show results """

        self.show_results_dialog = MDDialog(
                title=f'{translate("end_result")}:',
                text=f'{self.scr.game.nr_correct} / {self.scr.game.current_question}',
                size_hint=[.6, .4], auto_dismiss=False,
                buttons=[
                    MDFillRoundFlatButton(
                            text=translate("OK"), 
                            on_release=lambda *args:self.go_back_callback("OK",*args)) ] )
        self.show_results_dialog.ids.text.font_style = 'H3'
        self.show_results_dialog.open()

    #----------------------------------------------------------------#
    def go_back_callback(self, selection, *args):
        """ Go back - to selection screen - after initialiizing game"""

        self.scr.set_default_values()
        self.app.playing_game = False
        self.app.dataset = ''
        self.app.category = ''
        self.app.game_mode = ''
        self.app.game_data_type = ''
        self.app.set_value_from_config()
        self.show_results_dialog.dismiss(force=True)
        self.scr.go_to_previous_screen()
            