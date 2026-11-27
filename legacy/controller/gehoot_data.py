""" GeHoot Data (for the moment integrated, later to be read) """


######################################################################
class Data:
    """ A class to store game data """
    
    # Datasets and Categories
    DATASETS = {
        'countries': [
                'flag', 'silhouette',
                'population', 'surface', 'max_elevation', 'density',
                ],
        'cities': ['population', 'latitude', 'longitude'],
    }

    ICONS = {
        '': '',
        'countries': 'assets/images/countries.png',
        'cities': 'assets/images/cities.png',
        'flag': 'assets/images/flag.png',
        'silhouette': 'assets/images/silhouette.png',
        'population': 'assets/images/population.png',
        'surface': 'assets/images/surface.png',
        'max_elevation': 'assets/images/max_elevation.png',
        'latitude': 'assets/images/latitude.png',
        'longitude': 'assets/images/longitude.png',
        'density': 'assets/images/density.png',
        'guess': 'comment-question',
        'sort': 'sort-descending',
        'compare': 'compare',
        'assign': 'map-marker-question',
    }

    # Game Modes for Dataset (not yet in use)
    GAME_MODES = {
        'flag': ['assign', '', ''],
        'silhouette': ['assign', '', ''],
        'population': ['guess', 'sort', 'compare'], 
        'surface': ['guess', 'sort', 'compare'], 
        'max_elevation': ['guess', 'sort', 'compare'],
        'density': ['guess', 'sort', 'compare'],
        'latitude': ['guess', 'sort', 'compare'], 
        'longitude': ['guess', 'sort', 'compare'], 
        }

    # Detailed cofiguration of the game data
    GAME_DATA_CONFIG = {
        'countries': {
            'flag':
                { 'Type': 'image-flag',
                  'Unit': '' },
            'silhouette': 
                { 'Type': 'image-silhouette',
                  'Unit': '' },
            'population':
                { 'Type': 'number',
                  'Unit': 'M' }, 
            'surface': 
                { 'Type': 'number',
                  'Unit': 'km²' }, 
            'max_elevation': 
                { 'Type': 'number',
                  'Unit': 'm' },
            'density': 
                { 'Type': 'number',
                  'Unit': '/ km²' },
        },
        'cities': {
            'population': 
                { 'Type': 'number',
                  'Unit': 'M' },
            'latitude': 
                { 'Type': 'coordinate-lat',
                  'Unit': '°' },
            'longitude': 
                { 'Type': 'coordinate-lon',
                  'Unit': '°' },

        },
    }

    # Localization for datasets or categories
    TRANSLATIONS = {
        'EN': 
        {
            'countries': 'Countries',
            'country': 'Country',
            'cities': 'Cities',
            'city': 'City',
            'flag': 'Flag',
            'silhouette': 'Silhouette',
            'population': 'Population',
            'surface': 'Surface',
            'max_elevation': 'Max. Elevation',
            'density': 'Density',
            'latitude': 'Latitude',
            'longitude': 'Longitude',

            'home': 'Home',
            'selection': 'Selection',
            'play_game': 'Play Game',
            'user_data': 'User Data',
            'settings': 'Settings',
            'user_name': 'User Name',
            'guess': 'Guess',
            'sort': 'Sort',
            'compare': 'Compare',
            'assign': 'Assign',
            'PLAY': 'PLAY',
            'save_data': 'Save Data',
            'save': 'Save',
            'ask_cancel_game': 'Cancel game?',
            'ask_exit_app': 'Exit app?',
            'ask_exit_app_detail': 'All unsaved changes will be lost.',
            'YES': 'Yes',
            'NO': 'No',
            'loading_game': 'Loading game ',
            'continue_game': 'Continue game ',
            'warning': 'Warning',
            'pl_sel_game': 'Please select the game details first',
            'answer_data': 'Shown options',
            'end_result': 'Final results',
            'theme': 'Theme style',
            'switch': 'Switch',
            'font_scale': 'Text scale factor',
            'nr_questions': 'Nr. of questions',
            'reverse_mode': 'Reverse mode',
            # 'show_answers_data': 'Show answers',
            'alternative_mode': "Alternative mode",
            'show_flag': 'Show Flag',
            'show_silhouette': 'Show Silhouette',
        },
        'ES': 
        {
            'countries': 'Países',
            'country': 'País',
            'cities': 'Ciudades',
            'city': 'Ciudad',
            'flag': 'Bandera',
            'silhouette': 'Silueta',
            'population': 'Población',
            'surface': 'Superfície',
            'max_elevation': 'Altura Máx.',
            'density': 'Densidad',
            'latitude': 'Latitud',
            'longitude': 'Longitud',

            'home': 'Inicio',
            'selection': 'Selección',
            'play_game': 'Jugar',
            'user_data': 'Datos de Usuario',
            'settings': 'Configuración',
            'user_name': 'Nombre de Usuario',
            'guess': 'Adivinar',
            'sort': 'Ordenar',
            'compare': 'Comparar',
            'assign': 'Asignar',
            'PLAY': 'JUGAR',
            'save_data': 'Guardar Datos',
            'save': 'Guardar',
            'ask_cancel_game': '¿Terminar la partida?',
            'ask_exit_app': '¿Salir de la aplicación?',
            'ask_exit_app_detail': 'Todos los cambios no guardados se perderán.',
            'YES': 'Sí',
            'NO': 'No',
            'loading_game': 'Cargando partida',
            'continue_game': 'Continuado partida',
            'warning': 'Atención',
            'pl_sel_game': 'Por favor, selecciona primero las opciones del juego',
            'answer_data': 'Opciones presentadas',
            'end_result': 'Resultado final',
            'theme': 'Tema',
            'switch': 'Cambiar',
            'font_scale': 'Escala de texto',
            'nr_questions': 'Núm. de preguntas',
            'reverse_mode': 'Modo inverso',
            # 'show_answers_data': 'Mostrar respuestas',
            'alternative_mode': "Modo alternativo",
            'show_flag': 'Mostrar Bandera',
            'show_silhouette': 'Mostrar Silueta',
        },
        'DE': 
        {
            'countries': 'Länder',
            'country': 'Land',
            'city': 'Stadt',
            'cities': 'Städte',
            'flag': 'Flagge',
            'silhouette': 'Form',
            'population': 'Bevölkerung',
            'surface': 'Fläche',
            'max_elevation': 'Höchster Punkt',
            'density': 'Bewolkerungsdichte',
            'latitude': 'Breitengrad',
            'longitude': 'Längengrad',

            'home': 'Start',
            'selection': 'Auswahl',
            'play_game': 'Spielen',
            'user_data': 'Benutzerdaten',
            'settings': 'Einstellungen',
            'user_name': 'Benutzername',
            'guess': 'Raten',
            'sort': 'Sortieren',
            'compare': 'Vergleichen', 
            'assign': 'Zuordnen',
            'PLAY': 'SPIELEN',
            'save_data': 'Daten Speichern',
            'save': 'Speichern',                    
            'ask_cancel_game': 'Spiel abbrechen?',
            'ask_exit_app': 'App beenden?',
            'ask_exit_app_detail': 'Alle nicht gespeicherten Änderungen gehen verloren.',
            'YES': 'Ja',
            'NO': 'Nein',
            'loading_game': 'Spiel lädt',
            'continue_game': 'Spiel wird fortgesetzt',
            'warning': 'Warnung',
            'pl_sel_game': 'Bitte wählen Sie zuerst die Spieloptionen aus',
            'answer_data': 'Angezeigte Optionen',
            'end_result': 'Endergebnis',
            'theme': 'Themenstil',
            'switch': 'wechseln',
            'font_scale': 'Textskalierungsfaktor',
            'nr_questions': 'Anzhal Fragen',
            'reverse_mode': 'Rückwärtsmodus ',
            # 'show_answers_data': 'Antworten zeigen',
            'alternative_mode': "Alternativer Modus",
            'show_flag': 'Flagge zeigen',
            'show_silhouette': 'Form zeigen',            
        },
    }

