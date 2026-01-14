import interface
import random
import ice9
import ice9_i18n

#use modules ??
#fluid-set! ...

droppable_feature = 1
scores_disabled = 2

dealable_feature = 4


def g_msg():

    return #gettext msg "aisleriot"


joker=0
ace=1
king=13
queen=12
jack=11

club=0
diamond=1
heart=2
spade=3

black=0
red=1
down=0
right=1

deck = []
variable_list = []

class Frame:
    def __init__(self, parent):
        self.parent=parent
        pass

    def set(self, key, val):
        self.setattr(key, val)

    def setbang(self, key, val):
        if self.getattr(key):
            self.setattr(key, val)
        else
            raise KeyError('Variable not Found')

class Public(Frame):
    pass

class Local(Frame):
    pass

def define():
    pass
#maybe?

    def play_init():
        reset_surface()
        #set all of these

        slots = -
        horizpos=0
        vertpos=0
        in_game=False
        move=[]
        interface.set_statusbar_message(' ')
        
        history = []
        foundation_slots = []
        tableau_slots = []
        reserve_slots = []
        edge_slots = []
        corner_slots = []
        top_slots = []
        bottom_slots = []
        left_slots = []
        right_slots = []
        set_score(0)

class save_var:
    def __init__(self, nm, value):
        #define_public(nm, value)
        variable_list = nm.append #something??

def deck(list):
    def shuffle():
        pass

class Game(Frame, save_var):
    def set_deck(ace=0):
        if ace==1:
            pass
            #set ace high deck

    pass


def make_standard_deck():
    if ace == 14:
        #set deck = make_standard_deck_list_ace_high(2 club)
        game.set_deck(1)
    game.set_deck()

def make_joker_deck():
    #same


def make_standard_double_deck():
    #double it
    pass

def make_deck_list_ace_high():
    pass

def make_deck_list_ace_low():
    pass

def shuffle_card_list(cards):
    #use random
    return ...

def shuffle_deck():
    game.deck.shuffle()

def shuffle_slot(slot_id):
    #shuffle a set of the cards

def add_blank_slot():
    get_and_increment_position()

def add_carriage_return_slot():
    linefeed_position

def add_normal_slot(cards, _, tpye):
    pass

def add_extended_slot(cards, direction, ., type):
    pass

def add_partially_extended_slot(cards, direction, n, ., type):
    pass

def deal_cards(target_slot_id, slot_list):
    pass

def deal_cards_face_up(target_slot_id, slot_list):
    pass

def flip_top_card(slot_id):
    pass

def make_visible_top_card(slot_id):
    pass

def add_card(slot_id, card):
    pass

def add_cards(slot_id, cards):
    pass

def remove_card(slot_id):
    pass

def flippable(stock_slot, waste_slot, flip_limit):
    pass

def flip_stock(stock_slot, waste_slot, flip_limit, _ , rest):
    pass

def flip_deck(stock_slot, waste_slot):
    pass

def flip_card(card):
    pass

def make_visible_card():
    pass

def is_visible(card):
    pass

def get_suit(card):
    pass

def get_color(card):
    pass

def get_value(card):
    pass

def add_to_value(card, n):
    pass

def get_cards(slot_id):
    pass

def is_empty_slot(slot_id):
    pass

def any_slot_empty(slot_id):
    pass

def find_empty_slot(slots):
    pass

def find_card_helper(card, cards, n):
    pass

def find_card(slot, card):
    pass

def find_card_slot_helper(slot, card):
    pass

def find_card_slot(card):
    pass

def get_nth_card(slot_id, n):
    pass
