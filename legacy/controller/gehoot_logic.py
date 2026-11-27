""" Logic for the game """

# Standard Libraries
import random
from datetime import datetime
import copy
import os.path

######################################################################
class Player:
    """ Class for each player """

    #----------------------------------------------------------------#
    def __init__(self, name):
        """ Initialization """  
        self.name = name

    def set_name(self, name):
        """ Get the name of the player """
        self.name = name

    def get_name(self):
        """ Get the name of the player """
        return self.name


######################################################################
class Game:
    """ Class for each game played """

    #----------------------------------------------------------------#
    def __init__(self, data=[]):
        """ initialization """  

        self.players = []           # No players initially
        self.set_data(data)         # Set data if given
        self.set_player_mode()      # Single player
        self.set_nr_questions()     # 10 questions
        self.set_nr_options()       # 4 options
        self.set_nr_attempts()      # no retries
        self.set_timeout()          # deactivated
        self.game_mode = ''         # Game Mode
        self.player_mode = ''       # Player Mode

    #----------------------------------------------------------------#
    def set_data(self, data, data_config={}):
        """ Set the data and its configuration for the game """

        # All game variables set to initial
        self.initizalize_results()  

        # Get game data
        self.data = data if data else []
        self.data_unit = data_config.get('Unit')
        self.data_unit = self.data_unit if self.data_unit is not None else ''
        self.data_type = data_config.get('Type')
        if (self.data_type == 'number' or self.data_type is None or
            self.data_type[:11] == 'coordinate-'):
            try:
                self.data = [[x[0], float(x[1])] for x in self.data]
            except ValueError:
                pass

    #----------------------------------------------------------------#
    def initizalize_results(self):
        """ Initialize all game results (points, correct answers, ...) """
        
        self.questions = []         # Questions (raw)
        self.answers = []           # Answers (raw)
        self.question = []          # One question
        self.options = []           # One answer (options)
        self.current_question = 0   # Counter of current question
        self.current_answer = 0     # Counter of current answer (multiple)
        self.current_ok = False     # Check if last was right (boolean)
        self.nr_correct = 0         # Counter with right answers

    #----------------------------------------------------------------#
    def set_player_mode(self, mode="Single"):
        """ Set the player mode: default 'Single' """
        self.player_mode = mode

    #----------------------------------------------------------------#
    def set_game_mode(self, mode):
        """ Sets the game mode """
        self.game_mode = mode

    #----------------------------------------------------------------#
    def set_nr_questions(self, nr=10):
        """ Set the Number of questions: default 10 """
        self.nr_questions = nr
        data_records = len(self.data)
        if data_records and nr > data_records:
            self.nr_questions = data_records

    #----------------------------------------------------------------#
    def set_nr_options(self, nr=4):
        """ Set the Number of options: default 4, min=2, max=8 """
        
        self.nr_options = 2 if nr<2 else nr
        self.nr_options = 8 if nr>8 else nr

    #----------------------------------------------------------------#
    def set_nr_attempts(self, nr=1):
        """ Set the Number of attempts: default 11 """
        self.nr_attempts = nr

    #----------------------------------------------------------------#
    def set_timeout(self, time=0):
        """ Set the Number of attempts: default 11 """

        self.timeout = time

    #----------------------------------------------------------------#
    def set_value_ranges(self, p_min=2, p_max=15):
        """ Set the ranges in % to be considered for options in Guess mode """

        if self.game_mode == 'guess':
            p_min, p_max = (2, 12)
        elif self.game_mode == 'sort':
            p_min, p_max = (1.5, 9)
        elif self.game_mode == 'compare':
            p_min, p_max = (1.0, 6)
        elif self.game_mode == 'assign':
            p_min, p_max = (0, 2.5)

        self.range_min = min(p_min * (self.nr_options-0.5), 10)
        self.range_max = min(p_max * (self.nr_options-0.5), 80)

    #----------------------------------------------------------------#
    def join(self, player):
        """ A player joins a game """
        if player:
            if self.player_mode == "Single":
                self.players = []
            self.players.append(player)

    #----------------------------------------------------------------#
    def get_questions(self):
        """ Get Questions for one Game """

        if self.game_mode.lower() in ("guess", "sort", "assign"):                
            self.questions, self.answers = self._get_q_data(nr_opt=self.nr_options)
        elif self.game_mode.lower() == "compare":
            self.questions, self.answers = self._get_q_data(nr_opt=self.nr_options+1)

    #----------------------------------------------------------------#
    def _get_q_data(self, nr_opt=4):
        """ Get Questions and Answers, with value options """
        
        # Initialization
        self.set_value_ranges()
        data = sorted(self.data, key=lambda x: x[1])
        total = len(data)
        data = [[i, data[i][0], data[i][1], data[i][2:]] for i in range(total)]

        # Select questions (single)
        random.seed(datetime.now())
        questions = random.sample(data, self.nr_questions)

        # Select options for answers
        answers = []
        for i in range(self.nr_questions):

            # In case a matrix list with % of similarity
            q_idx = questions[i][0]
            q_list = data[q_idx][3]
            if q_list: 
                q_list = [float(x) for x in q_list]
                q_indexes = sorted(enumerate(q_list), key=lambda x: x[1], reverse=True)

            # default values
            answer = []
            sel_idx = questions[i][0] if not q_list else 0
            options = [sel_idx]
            max_dist = int(round(self.range_max*total/100))
            min_dist = int(round(self.range_min*total/100))

            # Select ranges above and below
            position = random.randrange(nr_opt) 
            diff = min(sel_idx, total - sel_idx)
            min_dist = 1 if diff < min_dist + nr_opt else min_dist             
            if sel_idx < nr_opt:
                position = 0
                if sel_idx > 0:
                    position = random.randrange(0,diff)
            if total - sel_idx < nr_opt:
                position = nr_opt-1
                if sel_idx < total:
                    position = random.randrange(max(nr_opt-1-diff,0),nr_opt-1)

            # Options smaller than solution
            lower_range = range(0,0)
            if position > 0:
                opt_needed = position
                lower_range = range(max(0, sel_idx-max_dist), max(0, sel_idx-min_dist))
                opt_idx = random.sample(lower_range, opt_needed)
                options.extend(opt_idx)
            # Options bigger than solution
            higher_range = range(total,total)
            if position < nr_opt-1:
                opt_needed = nr_opt-1 - position
                higher_range = range(min(total-1, sel_idx+min_dist-1), min(total, sel_idx+max_dist))
                opt_idx = random.sample(higher_range, opt_needed)
                options.extend(opt_idx)           

            # Compose options 
            values = [['']]
            if q_list:
                options = [q_indexes[x][0] for x in options]
            elements = [data[x] for x in options]
            for elem in elements:
                if elem[2] not in values:
                    values.append(elem[2])
                    answer.append(elem)
            # Replace duplicates values and add aditional
            duplicated = nr_opt - len(answer)
            while duplicated:
                new = data[random.randrange(total)]
                if new[2] not in values and (
                            new[0] in lower_range or new[0] in higher_range):
                    values.append(new[2])
                    answer.append(new)
                    duplicated -= 1
            # if not unsorted:
            #     answer.sort(key=lambda x: x[0])
            answers.append(answer)

        # Return data
        return questions, answers

    #----------------------------------------------------------------#
    def fetch_question(self, reset=False, reversed=False):
        """ Fetch Question and Options for one Question """

        if reset: 
            self.current_question = 0
            self.current_answer = 0
            
        self.reversed = reversed
        if self.game_mode.lower() == "guess":
            return self._fetch_q_data_guess()
        elif self.game_mode.lower() == "sort": 
            return self._fetch_q_data_sort()
        elif self.game_mode.lower() == "compare":
            return self._fetch_q_data_compare()
        elif self.game_mode.lower() == "assign":
            return self._fetch_q_data_assign()
        else:
            # print('\n\n\nThis option is not yet available !!! \n') 
            return None, None

    #----------------------------------------------------------------#
    def _fetch_q_data_guess(self):
        """ Fetch Question and Options for one Question """

        try: 
            # Read question, answer and options
            question = self.questions[self.current_question].copy()
            self.answers[self.current_question].sort(key=lambda x: x[0])
            options = self.answers[self.current_question].copy()
            # options = sorted(self.answers[self.current_question], key=lambda x: x[0]) 
            options_list = [row[0] for row in options]
            right_answer = [options_list.index(question[0])]
            question.append(right_answer)
            question_code = 'Code:'+question[1] if not self.reversed else self.format(question[2])

            # Set data for return
            self.question = question
            self.answer = options
            return_question = [self.current_question] + [[question_code]]
            if not self.reversed:
                return_options = [self.format(row[2]) for row in options]
            else:
                return_options = ['Code:'+row[1] for row in options]
            return return_question, return_options

        except Exception:
            return None, None

    #----------------------------------------------------------------#
    def _fetch_q_data_sort(self):
        """ Fetch Question and Options for one Question """

        try: 
            # Read question, answer and options
            question = self.questions[self.current_question].copy()
            self.answers[self.current_question].sort(key=lambda x: x[1])
            options = self.answers[self.current_question].copy()
            # options = sorted(self.answers[self.current_question], key=lambda x: x[1])
            options_index = [row[0] for row in options]
            options_sorted = sorted(options, key=lambda x: x[2], reverse=True)
            right_answer = []
            for opt in options_sorted:
                right_answer.append(options_index.index(opt[0]))
            question.append(right_answer)

            # Set data for return
            self.question = question
            self.answer = options
            return_question = [self.current_question] + [[]] + [[]]
            return_options = ['Code:'+row[1] for row in options]
            return return_question, return_options

        except Exception:
            return None, None

    #----------------------------------------------------------------#
    def _fetch_q_data_compare(self):
        """ Fetch Question and Options for one Question """

        try: 
            # Read question, answer and options
            self.data_type = 'times'
            question = self.questions[self.current_question].copy()
            options = copy.deepcopy(self.answers[self.current_question])
            # options_comp = options.copy()
            options.pop(0)
            for option in options:
                if option[2] > question[2]:
                    factor = -1 * option[2] / question [2]
                else:
                    factor = question [2] / option[2]
                option[2]= factor
            random.shuffle(options)

            # Adapt question and find answer
            question[0] = options[0][0]
            question[1] = ['Code:'+question[1], 'Code:'+options[0][1]]
            options.sort(key=lambda x: x[2], reverse=True)
            options_index = [row[0] for row in options]
            right_answer = [options_index.index(question[0])]
            question.append(right_answer)

            # Set data for return
            self.question = question
            self.answer = options
            return_question = [self.current_question]  + [question[1]]
            return_options = [self.format(row[2]) for row in options]
            return return_question, return_options

        except Exception:
            return None, None

    #----------------------------------------------------------------#
    def _fetch_q_data_assign(self):
        """ Fetch Question and Options for one Question """

        try: 
            # Read question, answer and options
            question = self.questions[self.current_question].copy()
            self.answers[self.current_question].sort(key=lambda x: x[0])
            options = self.answers[self.current_question].copy()
            # options = sorted(self.answers[self.current_question], key=lambda x: x[0]) 
            options_list = [row[0] for row in options]
            right_answer = [options_list.index(question[0])]
            question.append(right_answer)
            question_code = 'Data:'+question[1] if not self.reversed else 'Code:'+question[2]

            # Set data for return
            self.question = question
            self.answer = options
            return_question = [self.current_question] + [[question_code]]
            if not self.reversed:
                return_options = ['Code:'+row[2] for row in options]
            else:
                return_options = ['Data:'+row[1] for row in options]
            return return_question, return_options

        except Exception:
            return None, None

    #----------------------------------------------------------------#
    def check_answer(self, user_answer):
        """ Get back the right answer for current question """

        if not self.question:
            return False

        answer = ''
        self.current_ok = False

        # In case of just guessing a value
        # or Comparing two records
        if self.game_mode.lower() in ("guess", "compare", "assign"):
            answer = self.question[4][0]
            if answer == user_answer:
                self.nr_correct += 1
                self.current_ok = True
            self.current_question += 1
            self.current_answer = 0


        # In case of guessing the right sorting (descending)
        if self.game_mode.lower() == "sort": 
            answer = self.question[4][self.current_answer]
            if answer == user_answer:
                if self.current_answer < self.nr_options-2:
                    self.current_answer += 1
                else:
                    self.nr_correct += 1
                    self.current_ok = True
                    self.current_question += 1
                    self.current_answer = 0
            else:
                self.current_question += 1
                self.current_answer = 0

        # # In case of comparing two records
        # if self.game_mode.lower() == "compare": 
        #     pass
        #     #jrm to be done

        # else:
        #     # print('\n\n\nThis option is not yet available !!! \n') 
        #     pass

        return answer

    #----------------------------------------------------------------#
    def format(self, x):
        """ Format the value to be returned depending on the data type """

        # All numbers set with European formatting
        if self.data_type == 'number':
            if x>1000:
                return_string = f'{x:15,.0f}'
            elif x>100:
                return_string = f'{x:15,.1f}'
            elif x>0.01:
                return_string = f'{x:15,.3f}'
            else:
                return_string = f'{x:15,.4f}'
            return_string = return_string.lstrip().replace(",", "X").replace(".", ",").replace("X", ".")
            return return_string + '   ' + self.data_unit

        # All percentages with one decimal and European formatting
        if self.data_type == 'times':
            data_prefix = '-  ' if x < 0 else '+  '
            data_suffix = '  x'
            x = abs(x)
            return_string = f'{x:15,.1f}'
            return_string = return_string.lstrip().replace(",", "X").replace(".", ",").replace("X", ".")
            return data_prefix + return_string + data_suffix

        # Coordinates
        if self.data_type[:11] == 'coordinate-':
            data_suffix = ''
            x = float(x)
            if self.data_type[-3:] == 'lat':
                data_suffix = 'N' if x > 0 else 'S'
            elif self.data_type[-3:] == 'lon':
                data_suffix = 'E' if x > 0 else 'W'
            x = abs(x)
            return_string = f'{x:8,.2f}'
            return_string = return_string.lstrip().replace(",", "X").replace(".", ",").replace("X", ".")
            return return_string + ' ' + self.data_unit + ' ' + data_suffix


        # Others (just return sent value)
        return x