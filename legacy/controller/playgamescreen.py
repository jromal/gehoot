import os.path
import sys
import csv
import io
from PIL import Image as PImage
import base64

# Kivy and KivyMD Libraries
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.button import MDFlatButton
from kivymd.uix.snackbar import Snackbar
from kivy.lang import Builder
from kivy.clock import Clock
from kivy.uix.image import Image, CoreImage

# Import own screens and widgets
from controller.gehoot_data import Data
from controller.gehoot_logic import Player, Game
from controller.playgamestandardscreen import PlayGameStandardScreen
from controller.classes import convert_font_size, translate

######################################################################
class PlayGameScreen(MDScreen):
    """ The Game pre-screen """

    #----------------------------------------------------------------#
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.app = MDApp.get_running_app()

        # Initialize game and player objects
        self.game = Game()
        self.player = Player(name='Player #1')

        # Variables for popup and flow
        self.previous_screen = 'selection_screen'
        self.next_screen = 'playgamestandard_screen'

        # Screens dictionary: (id, name)
        self.play_game_screen_list = {
            PlayGameStandardScreen: "playgamestandard_screen",
        }

        # Setup all game screens
        self.screen_manager = self.ids.game_screen_manager
        for screen, identification in self.play_game_screen_list.items():
            kv_file = identification.replace("_", "")
            Builder.load_file(os.path.join(self.app.folder, f"view/{kv_file}.kv"))
            self.screen_manager.add_widget(screen(name=identification))

    #----------------------------------------------------------------#
    def on_pre_enter(self):
        """ Select the right screen for the type of game """

        # # Go back if screen settings not yet selected
        # if ( not self.app.dataset or not self.app.category 
        #      or not self.app.game_mode) and not self.app.playing_game:
        #     self.snackbar = Snackbar(
        #                 text=f'{translate("pl_sel_game")}',
        #                 duration=1.0)
        #     self.snackbar.open()
        #     self.go_to_previous_screen()
        #     # Clock.schedule_once(self.go_to_previous_screen, 0.8)
        #     return False
        
        # Select the right next screen (now fixed, later with logic for images)
        self.answer_opacity = 1
        self.next_screen = 'playgamestandard_screen'
        self.game_screen = self.screen_manager.get_screen(self.next_screen)

        # Call the game screen (inside popup routine)
        if self.app.playing_game:
            self.snackbar = Snackbar(
                        text=f'{translate("continue_game")} ...',
                        duration=0.5)
            self.snackbar.open()
        else:
            self.setup_game()
            self.snackbar = Snackbar(
                        text=f'{translate("loading_game")} ...',
                        duration=0.5)
            self.snackbar.open()
        self.go_to_next_screen()
        # Clock.schedule_once(self.go_to_next_screen, 0.4)

    #----------------------------------------------------------------#
    def go_to_next_screen(self, widget=None): 
        self.screen_manager.current = self.next_screen

    #----------------------------------------------------------------#
    def go_to_previous_screen(self, widget=None): 
        self.app.screen_manager.current = self.previous_screen

    #----------------------------------------------------------------#
    def setup_game(self):
        """ Initialize Game """

        # Setup initial game parameters
        self.set_default_values()
        self.get_game_data()
        self.game_screen.set_initial_question()

    #----------------------------------------------------------------#
    def set_default_values(self):
        """ Set default game values """

        self.app.playing_game = True
        self.game.set_player_mode(mode='Single')
        self.game.set_nr_questions(nr=self.app.nr_questions)
        self.game.set_nr_options(nr=4)
        self.game.set_nr_attempts(nr=1)
        self.game.set_timeout(time=0)
        self.game.join(player=self.player)


    #----------------------------------------------------------------#
    def get_game_data(self):

        # Get Data folder
        game_data_folder = os.path.join(self.app.folder, 'data')
        self.game_data_folder = os.path.join(game_data_folder, self.app.dataset)
        csv.field_size_limit(2147483647)    # C integer max value

        # Read the CSV file (UTF-8)
        try: 
            self.game_data = []
            self.data_codes = {}
            filename = os.path.join(self.game_data_folder, f'{self.app.category}.csv')
            with open(filename, 'r', encoding='utf-8-sig') as myfile:
                csv_reader = csv.reader(myfile, delimiter=";")
                game_data = list(csv_reader)
                game_data = game_data[1:]
                for item in game_data:
                    self.data_codes[item[0]] = item[2]
                [j.pop(2) for j in game_data]
                self.game_data = game_data
        except Exception:
            # self.app.screen_manager.current = self.previous_screen
            self.go_to_previous_screen()
            return False

        # Read data configuration
        self.game_data_type = ''
        if self.app.dataset:
            data_config_dataset = Data.GAME_DATA_CONFIG.get(self.app.dataset)
            self.game_data_config = data_config_dataset.get(self.app.category)
            self.game_data_type = self.game_data_config.get('Type') 

        # Get Translation data from csv file (UTF-8)
        try: 
            language = self.app.user_language
            self.translations = {}
            filename = os.path.join(self.game_data_folder, 'translations.csv')
            with open(filename, 'r', encoding='utf-8-sig') as myfile:
                csv_reader = csv.reader(myfile, delimiter=";")
                translations = list(csv_reader)
                for i in range(len(translations[0]),1,-1):
                    if translations[0][i-1] != language:
                        [j.pop(i-1) for j in translations] 
                translations = translations[1:]
                for item in translations:
                    self.translations[item[0]] = item[1]
        except Exception:
            pass

        # Get Flags in csv file in base64 of the png file
        try: 
            self.flags = {}
            filename = os.path.join(self.game_data_folder, 'data_flags.csv')
            with open(filename, 'r', encoding='utf-8-sig') as myfile:
                csv_reader = csv.reader(myfile, delimiter=";")
                flags = list(csv_reader)
                for item in flags:
                    self.flags[item[0]] = item[1]
        except Exception:
            pass

        # Get silhouettes in csv file in base64 of the png file
        try: 
            self.silhouettes = {}
            filename = os.path.join(self.game_data_folder, 'data_silhouettes.csv')
            with open(filename, 'r', encoding='utf-8-sig') as myfile:
                csv_reader = csv.reader(myfile, delimiter=";")
                silhouettes = list(csv_reader)
                for item in silhouettes:
                    self.silhouettes[item[0]] = item[1]
        except Exception:
            pass

    #----------------------------------------------------------------#
    def get_code(self, widget, code, limit, def_font=None):

        # Decativate conversions in case of images
        if self.game_data_type == 'image-flag':
            self.app.convert_to_flag = False

        # Remove the previous image and text
        for child in widget.children:
            if 'Image' in str(type(child)):
                widget.remove_widget(child)
        md_bg_color = widget.md_bg_color[:3]
        md_bg_color.append(1)
        widget.md_bg_color = md_bg_color
        widget.text = ''

        # Convert code into text and format it
        self.get_code_text(widget, code, ['Data:','Code:'], limit)
        if not self.get_code_alternative(widget, code, prefix='Data:'):
            if not self.get_code_alternative(widget, code, prefix='Code:'):
                self.get_code_text(widget, code, ['Data:','Code:'], limit)

        # Change font_style depending on text length
        if def_font and limit and widget.text:
            try: widget.font_style = convert_font_size(def_font, limit, widget.text)
            except: pass    # keep default font style definition

    #----------------------------------------------------------------#
    def get_code_text(self, widget, code, prefix, limit):
        """ Set as centered text the name of the code in the local language """
        try: 
            code = [x[5:] if x[:5] in prefix else x for x in code]
            widget_text = ''
            for qline in code:
                qline = qline[5:] if qline[:5] in prefix else qline
                widget_text += self._get_code_text(code=qline, limit=limit) + '\n'
            widget.text = widget_text[:-1] if widget_text else ''
            widget.ids.lbl_txt.halign = 'center'
        except:
            pass

    #----------------------------------------------------------------#
    def _get_code_text(self, code, limit=15):

        # Get translation
        text = ''
        try: text = self.translations.get(code)
        except: return text
        if not text:
            try: text = self.data_codes.get(code)
            except: return text
        if not text:
            text = code
        # Check if it is too big
        try:
            text_l = len(text)
            if limit != 0:
                limit = text_l//2 if text_l>limit else limit
                if text_l > limit:
                    spaces = [i for i, ltr in enumerate(text) if ltr == ' ']
                    cut = min(spaces, key=lambda x:abs(x-limit))
                    text = text[:cut] + '\n' + text[cut+1:]
        except:
            pass
        return text


    #----------------------------------------------------------------#
    def _get_max_text_length(self, text):
        """ split text string at \n and get max length of each part """

        text_lines = text.splitlines()
        max_length = 0
        for line in text_lines:
            max_length = len(line) if len(line)>max_length else max_length
        return max_length

    #----------------------------------------------------------------#
    def get_code_alternative(self, widget, code, prefix):
        """ Get the code as flag, image, ... """

        widget.text = ''
        code = [x[5:] for x in code if x[:5]==prefix]
        if not code or not widget:
            return False

        file_type = ''
        if prefix == "Data:":
            if self.game_data_type == 'image-flag':
                file_type = 'flag'
            elif self.game_data_type == 'image-silhouette':
                file_type = 'silhouette'
        elif prefix == "Code:":
            if self.app.convert_to_flag and self.game_data_type != 'image-flag':
                file_type = 'flag'
            elif self.app.convert_to_silhouette and self.game_data_type != 'image-silhouette':
                file_type = 'silhouette'
        if not file_type:
            return False

        try:
            data = None            

            # Read flag binary data into image
            images_data = []
            if file_type == 'flag':
                for cd in code:
                    binary_data = self.flags.get(cd)
                    if binary_data is None:
                        return False
                    flag = base64.b64decode(binary_data)
                    data = io.BytesIO(flag)
                    images_data.append(data)

            # Read silhouette binary data into image
            if file_type == 'silhouette':
                for cd in code:
                    binary_data = self.silhouettes.get(cd)
                    if binary_data is None:
                        return False
                    flag = base64.b64decode(binary_data)
                    data = io.BytesIO(flag)
                    images_data.append(data)

            # Concatenate images
            img_data = self._concat_images(images_data)

            # Add new image (and clean text)
            core_image = CoreImage(img_data, ext="png") 
            texture = core_image.texture
            img = Image(texture=texture)
            img.size_hint = (0.8, 0.8)
            widget.add_widget(img)
            md_bg_color = widget.md_bg_color[:3]
            md_bg_color.append(0)
            widget.md_bg_color = md_bg_color
            self.answer_opacity = 0
            return True

        except:
            widget.text = f'ERROR: {code}'
            pass

        return False

    #----------------------------------------------------------------#
    def _concat_images(self, img):
        """ Concatenate images (same height) """

        if len(img) == 1:
            return img[0]

        if len(img) == 0:
            return ''
        
        if len(img) == 2:
            # from https://note.nkmk.me/en/python-pillow-concat-images/
            img1 = PImage.open(img[0])
            img2 = PImage.open(img[1])
            bg_color = tuple([int(x*255) for x in self.app.theme_cls.bg_normal[:3]])
            new_img = PImage.new('RGB', (img1.width + img2.width+30, img1.height), bg_color)
            new_img.paste(img1, (0, 0))
            new_img.paste(img2, (img1.width+30, 0))
            # imgIO = io.BytesIO()
            # new_img.save(imgIO, ext='png')
            with io.BytesIO() as imgIO:
                new_img.save(imgIO, format="GIF")
                imgIO.seek(0)
                img_data = io.BytesIO(imgIO.read())
            return img_data

