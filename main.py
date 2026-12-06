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
    count = choose_number('Number of players (1-4): ', 1, 4)
    players = []
    for i in range(count):
        while True:
            name = input(f'Player {i + 1} name: ').strip()
            if name and name.casefold() not in [p['name'].casefold() for p in players]:
                break
            print('Enter a unique, nonempty name.')
        players.append({'name': name, 'health': 100, 'score': 0,
                        'disabled_ids': set(), 'total_time': 0.0})
    recent = []
    for round_number in range(1, MAX_ROUNDS + 1):
        active = [p for p in players if p['health'] > 0 and
                  find_components(COMPONENTS, p['disabled_ids'], p['health'])]
        if not active:
            break
        print(f'\n--- ROUND {round_number} ---')
        questions = build_challenge_plan(round_number, recent, len(active))
        attempts = []
        selected = {}
        for player, question in zip(active, questions):
            name = player['name']
            print(f"\n{name} | Health: {player['health']} | Score: {player['score']}")
            available = find_components(COMPONENTS, player['disabled_ids'], player['health'])
            for i, component in enumerate(available, 1):
                print(f"{i}. {component['id']} (risk {component['risk']})")
            component = available[choose_number('Choose component: ', 1, len(available)) - 1]
            selected[name] = component
            input('Press Enter when ready...')
            start = time.monotonic()
            raw = input(f"{question['left']} {question['operator']} {question['right']} = ")
            elapsed = time.monotonic() - start