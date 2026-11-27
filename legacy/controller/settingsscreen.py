# Kivy and KivyMD Libraries
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.picker import MDThemePicker
from kivymd.uix.slider import MDSlider


######################################################################
class SettingsScreen(MDScreen):

    #----------------------------------------------------------------#
    def __init__(self, **kw):
        super().__init__(**kw)
        self.app = MDApp.get_running_app()

    #----------------------------------------------------------------#
    def on_pre_enter(self):
        pass


    #----------------------------------------------------------------#
    def select_theme(self):

        theme_dialog = MDThemePicker()
        theme_dialog.open()
        theme_dialog.bind(on_dismiss=self.set_theme)
        theme_dialog.on_dismiss

    #----------------------------------------------------------------#
    def set_theme(self, widget):

        theme = f'{widget.theme_cls.primary_palette},' + \
                f'{widget.theme_cls.accent_palette},' + \
                f'{widget.theme_cls.theme_style}'
        self.app.config.set("Game", "theme", theme)
        self.app.config.write()
        self.app.set_value_from_config()

    #----------------------------------------------------------------#
    def set_default_theme(self):
        theme = "Teal,Blue,Light"
        self.app.config.set("Game", "theme", theme)
        self.app.config.write()
        self.app.set_value_from_config()

    #----------------------------------------------------------------#
    def set_font_scale(self, value):
        """ Set the font scale factor """
  
        self.app.config.set("Game", "font_scale", str(int(value)))
        self.app.config.write()
        self.app.set_value_from_config()


    #----------------------------------------------------------------#
    def set_nr_questions(self, value):
        """ Set the number of questions """
  
        self.app.config.set("Game", "nr_questions", str(int(value)))
        self.app.config.write()
        self.app.set_value_from_config()

    #----------------------------------------------------------------#
    def set_reverse_mode(self, widget, value):
        """ Set the reverse mode """

        if value:
            self.app.config.set("Game", "reverse_mode", True)
        else:
            self.app.config.set("Game", "reverse_mode", False)
        self.app.config.write()
        self.app.set_value_from_config()

    # #----------------------------------------------------------------#
    # def set_show_answers_data(self, widget, value):
    #     """ Set option to show options after answering """

    #     if value:
    #         self.app.config.set("Game", "show_answers_data", True)
    #     else:
    #         self.app.config.set("Game", "show_answers_data", False)
    #     self.app.config.write()
    #     self.app.set_value_from_config()

    #----------------------------------------------------------------#
    def conversion_activation(self, widget, value):
        """ Set the converstion active """

        if value:
            self.app.config.set("Game", "conversion_activation", True)
        else:
            self.app.config.set("Game", "conversion_activation", False)
            self.set_convert_to_flag(self, False)
            self.app.config.set("Game", "convert_to_flag", False)
            self.set_convert_to_silhouette(self, False)
            self.app.config.set("Game", "convert_to_silhouette", False)
        self.app.config.write()
        self.app.set_value_from_config()

    #----------------------------------------------------------------#
    def set_convert_to_flag(self, widget, value):
        """ Show flag instead of names """

        if value and self.app.conversion_activation:
            self.app.config.set("Game", "convert_to_flag", True)
        else:
            widget.active = False
            self.app.config.set("Game", "convert_to_flag", False)
        self.app.config.write()
        self.app.set_value_from_config()
    
    #----------------------------------------------------------------#
    def set_convert_to_silhouette(self, widget, value):
        """ Show silhouette instead of names """

        if value and self.app.conversion_activation:
            self.app.config.set("Game", "convert_to_silhouette", True)
        else:
            widget.active = False
            self.app.config.set("Game", "convert_to_silhouette", False)
        self.app.config.write()
        self.app.set_value_from_config()
    
    #----------------------------------------------------------------#
    def show_theme_picker(self):
        theme_dialog = MDThemePicker()
        theme_dialog.open()