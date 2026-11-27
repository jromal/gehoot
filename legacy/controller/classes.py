# Standard Libraries
from functools import partial, wraps

# Kivy and kivymd libraries
from kivymd.app import MDApp

from kivymd.icon_definitions import md_icons
from kivymd.color_definitions import colors
from kivymd.uix.label import MDLabel
from kivymd.uix.card import MDCard
from kivymd.uix.list import MDList
from kivymd.uix.floatlayout import MDFloatLayout
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDIconButton, MDFillRoundFlatIconButton
from kivymd.uix.list import OneLineIconListItem, IconLeftWidget
from kivymd.icon_definitions import md_icons

from kivy.uix.floatlayout import FloatLayout
from kivy.uix.image import Image
from kivy.uix.scrollview import ScrollView
from kivy.uix.boxlayout import BoxLayout

from kivy.utils import get_color_from_hex
from kivy.properties import ObjectProperty
from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import MetricsBase
from kivy.clock import Clock

# Import own screens and widgets
from controller.gehoot_data import Data


# # Global Variables for Colors (red, green and blue)
# COLOR_RED_LIGHT = get_color_from_hex(colors['Red']['500'])
# COLOR_RED_DARK = get_color_from_hex(colors['Red']['900'])
# COLOR_GREEN_LIGHT = get_color_from_hex(colors['Green']['500'])
# COLOR_GREEN_DARK = get_color_from_hex(colors['Green']['900'])
# COLOR_BLUE_LIGHT = get_color_from_hex(colors['Blue']['500'])
# COLOR_BLUE_DARK = get_color_from_hex(colors['Blue']['900'])



######################################################################
class ListIcon(OneLineIconListItem):
    """ A list of with an icon and text """

    value_dataset = ObjectProperty(None)
    value_category = ObjectProperty(None)

    def __init__(self, **kwargs):
        super().__init__()

        try: self.text = kwargs.get("text")
        except ValueError: self.text = ''
        try: self.font_style = convert_font_size(font=16, limit=32, text=self.text+'----')
        except: pass    # keep default font style definition
        self.valign = 'middle'
        self.icon = IconLeftWidget(icon=kwargs.get("icon"))
        try:
            self.value_dataset = kwargs.get("value_dataset")
            self.value_category = kwargs.get("value_category")
        except: pass
        self.add_widget(self.icon)
        self.on_release = kwargs.get("on_release")


######################################################################
class DatasetCard(MDFloatLayout):

    value_dataset = ObjectProperty(None)
    value_category = ObjectProperty(None)

    def __init__(self, **kwargs):
        super().__init__()
        # self.parent = kwargs['parent']

        # Read data
        dataset = kwargs['dataset']
        categories = kwargs['categories']
        texts = kwargs['descriptions']
        icons = kwargs['icons']
        func = kwargs['func']
        
        #  Create a card for one dataset
        self.value_dataset = dataset
        self.boxlayout= MDBoxLayout(orientation='vertical')

        # Card with image and separator
        self.image = Image(source=f'assets/images/{dataset}.jpg', 
                           allow_stretch=True, 
                           keep_ratio=False)
        self.card = MDCard(size_hint=(0.9,0.9), 
                           pos_hint={'center_x': 0.5, 'center_y': 0.5})
        self.label = MDLabel(size_hint=(1.0,0.05))

        # Scrollview amd list of categories
        self.scrollview = ScrollView(size_hint=(0.9,0.7), 
                                     pos_hint= {'center_x': .5, 'center_y': .5})
        self.list = MDList()    
        for category in categories:
            text = texts.get(category)
            # icon = icons.get(category)
            icon = f'assets/images/{category}.png'
            self.item = ListIcon(text=text, 
                                 icon=icon,
                                 value_dataset=dataset,
                                 value_category=category,
                                 valign='middle',
                                #  font_style='H4',
                                 on_release=partial(func, dataset, category))
                                #  on_release=lambda x: x)
            self.list.add_widget(self.item)
        self.scrollview.add_widget(self.list)

        # Add all main widgets
        self.card.add_widget(self.image)
        self.boxlayout.add_widget(self.card)
        self.boxlayout.add_widget(self.label)
        self.boxlayout.add_widget(self.scrollview)
        self.add_widget(self.boxlayout)



######################################################################
#       Functions
######################################################################

#----------------------------------------------------------------#
def translate(text, all=False):
    """ Translate a text to the user selected language """

    app = MDApp.get_running_app()

    # in case all translations are requested
    if all:
        descriptions = {}
        try: 
            descriptions = Data.TRANSLATIONS.get('EN')
            descriptions = Data.TRANSLATIONS.get(app.user_language)
        except: 
            pass
        return descriptions

    # Return single translation
    translated = ''
    try:
        translated = Data.TRANSLATIONS.get('EN').get(text)
        translated = Data.TRANSLATIONS.get(app.user_language).get(text)
    except:
        translated = text        
    return translated if translated else text


#----------------------------------------------------------------#
def convert_font_size(font, limit, text):
    """ 
    Give back "font style" for a given font size, target length and text length: 
    - font_size: pixels of target font size (480 px width and dendity = 1)
    - length_limit: target max. nr. of chars with standrd font size and screen
    - text: multiline text to determine biggest text line
    """
    app = MDApp.get_running_app()
    font_sizes = [
        (10, 'Overline'), (12, 'Caption'), (14, 'Body2'), (16, 'Body1'),
        (20, 'H6'), (24, 'H5'), (34, 'H4'), (48, 'H3'), (60, 'H2'), (96, 'H1')]

    WIDTH_REFERENCE = 480
    Metrics = MetricsBase()
    scaled_width = WIDTH_REFERENCE * Metrics.density
    
    font_factor = (0.5 + app.font_scale/10) * app.root.width / scaled_width
    font_size = int(font * font_factor)
    max_text = get_max_text_length(text)
    text_factor = max_text / limit
    
    # max_font = 10
    max_style = 'Overline'
    try:
        font_max = int(font_size * font_factor / text_factor)
        for size in font_sizes:
            if size[0] <= font_max and size[0] <= font_size:
                # max_font = size[0]
                max_style = size[1]
    except:
        pass
    return max_style

#----------------------------------------------------------------#
def get_max_text_length(text):
    """ split text string at \n and get max length of each part """

    text_lines = text.splitlines()
    max_length = 0
    for line in text_lines:
        max_length = len(line) if len(line)>max_length else max_length
    return max_length


# #----------------------------------------------------------------#
# # from https://stackoverflow.com/questions/47961043/using-kivy-clock-to-wait-before-execution
# def yield_to_sleep(func):
#     """ Yield function to "sleep" without blocking the program """
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         gen = func()
#         def next_step(*_):
#             try:
#                 t = next(gen)  # this executes 'func' before next yield and returns control to you
#             except StopIteration:
#                 pass
#             else:
#                 Clock.schedule_once(next_step, t)  # having control you can resume func execution after some time
#         next_step()
#     return wrapper

