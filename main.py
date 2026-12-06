"""Terminal demo connecting the five Countdown algorithms."""
import time
from challenge_plan import build_challenge_plan
from components import find_components
from judge_player_attempts import judge_player_attempts
from resolveplayereffects import resolve_player_effects
from calculate_standings import calculate_standings

COMPONENTS = [
    {'id': 'Power', 'requires': [], 'risk': 1, 'min_health': 1},
    {'id': 'Circuit', 'requires': [], 'risk': 2, 'min_health': 20},
    {'id': 'Control', 'requires': ['Power'], 'risk': 2, 'min_health': 20},
    {'id': 'Core', 'requires': ['Circuit', 'Control'], 'risk': 3, 'min_health': 30},
]
RULES = {'success_points': 50, 'failure_damage': 10}
ROUND_SECONDS = 15
MAX_ROUNDS = 8


def choose_number(prompt, minimum, maximum):
    while True:
        try:
            number = int(input(prompt))
            if minimum <= number <= maximum:
                return number
        except ValueError:
            pass
        print(f'Enter a number from {minimum} to {maximum}.')


def main():
    print('=' * 48)
    print('                  COUNTDOWN')
    print('=' * 48)
    print('Disable all four components by solving math challenges.')
    print('Higher risk earns more points but costs more health on failure.')
    print(f'You have {ROUND_SECONDS} seconds per answer and {MAX_ROUNDS} rounds.')
    print('The timer is checked when you submit your answer.')