import time
import json
from challenge_plan import build_challenge_plan
from components import find_components
from judge_player_attempts import judge_player_attempts
from resolveplayereffects import resolve_player_effects
from generate_player_performance_report import generate_player_performance_report
from calculate_standings import calculate_standings

def load_config():
    """
    Load the game configuration from a JSON file.
    Returns:
        dict: Component definitions, game rules, round time limit, and maximum number of rounds.

    Author: Angel Arroyo Buitrago
    """
    with open("config.json", "r") as file:
        config = json.load(file)

    return config

class Player:
    """
    Represent a player and manage their state throughout Countdown.
    Tracks the player's health, score, disabled components,total response time, and ability to continue playing.

    Author: Angel Arroyo Buitrago
    """

    def __init__(self, name, components, rules):
        """
        Initialize a player with their starting game state.
        Args:
            name (str): The player's name.
            components (list[dict]): Components in the game.
            rules (dict): Scoring and damage rules.

        Author: Angel Arroyo Buitrago
        """
        self.name = name
        self.health = 100
        self.score = 0
        self.disabled_ids = set()
        self.total_time = 0.0
        self.components = components
        self.rules = rules

    def get_available_components(self):
        """
        Find components the player is currently eligible to disable.

        Returns:
            list[dict]: Available components based on the player's health and previously disabled components.

        Author: Angel Arroyo Buitrago
        """
        return find_components(
            self.components,
            self.disabled_ids,
            self.health
        )

    def can_play(self):
        """
        Determine whether the player can continue playing.

        Returns:
            bool: True if the player has remaining health and available components, otherwise False.

        Author: Angel Arroyo Buitrago
        """
        if self.health <= 0:
            return False

        return len(self.get_available_components()) > 0

    def apply_effects(self, outcome):
        """
        Update the player's state based on their attempt.

        Args:
            outcome (dict): The result of the player's attempt.
        
        Author: Angel Arroyo Buitrago
        """
        updated = resolve_player_effects(
            self.to_dict(),
            [outcome],
            self.rules
        )

        self.health = updated["health"]
        self.score = updated["score"]
        self.disabled_ids = updated["disabled_ids"]

    def to_dict(self):
        """Convert the player's current state into a dictionary.

        Returns:
            dict: The player's name, health, score, disabled components, and total response time.
        
        Author: Angel Arroyo Buitrago
        """
        return {
            "name": self.name,
            "health": self.health,
            "score": self.score,
            "disabled_ids": self.disabled_ids,
            "total_time": self.total_time
        }

def display_header(title):
    """
    Display a centered section header.
    Args:
        title (str): The title to display.
    Author: Angel Arroyo Buitrago
    """

    print("\n" + "=" * 48)
    print(title.center(48))
    print("=" * 48)
    
def choose_number(prompt, minimum, maximum):
    """
    Ask the user for a number within the allowed range.

    Continue asking until the user enters a valid integer.

    Args:
        prompt (str): The message displayed to the user.
        minimum (int): The smallest allowed number.
        maximum (int): The largest allowed number.

    Returns:
        int: The valid number entered by the user.
    Author: Angel Arroyo Buitrago
    """
    while True:
        try:
            number = int(input(prompt))

            if minimum <= number <= maximum:
                return number

        except ValueError:
            pass

        print(f"Enter a number from {minimum} to {maximum}.")

def display_components(player, available):
    """
    Display the current status of each component.
    Show whether each component is available, locked, or disabled, along with the player's overall progress.

    Args:
        player (Player): The current player.
        available (list[dict]): Components available to the player.
    Author: Angel Arroyo Buitrago
    """

    available_ids = []

    for component in available:
        available_ids.append(component["id"])

    print("\nCOMPONENT STATUS")

    for component in player.components:
        component_id = component["id"]

        if component_id in player.disabled_ids:
            status = "DISABLED"

        elif component_id in available_ids:
            status = "AVAILABLE"

        else:
            status = "LOCKED"

        print(f"{component_id:10}: {status}")

    completed = len(player.disabled_ids)
    total = len(player.components)

    print(f"\nProgress: {completed}/{total} components disabled")

def check_player_status(player):
    """
    Check if a player has completed the game or cannot continue.
    Args:
        player (Player): The player whose status is being checked.
    Author: Angel Arroyo Buitrago
    """

    if len(player.disabled_ids) == len(player.components):
        print(f"\nCongratulations {player.name}!")
        print("You have successfully disabled all components.")

    elif player.health <= 0:
        print(f"\n{player.name} has been eliminated.")
        print("You have run out of health.")

    elif not player.can_play():
        print(f"\n{player.name} can no longer continue.")
        print("You do not meet the remaining component requirements.")
            
def play_again():
    """
    Ask the player if they want to play another round.
    Returns:
        bool: True if the user wants to play again,
            otherwise False.
    Author: Nathan Londres
    """
    
    while True:
        
        choice = input("\nWould you like to play again (y/n) ").strip().lower()
        
        if choice in ("y", "yes"):
            
            return True
        
        if choice in ("n", "no"):
            
            return False
        
        print("Please enter 'y'/'yes' or 'n'/'no'.")

def main():
    """
    Run the Countdown game.
    Load the game configuration, create players, generate math questions, collect player attempts, evaluate answers, update player states, and display the final standings.
    Author: Angel Arroyo Buitrago
    Techniques: F-strings containing expressions.
    """
    # Load game configuration
    config = load_config()
    components = config["components"]
    rules = config["rules"]
    round_seconds = config["round_seconds"]
    max_rounds = config["max_rounds"]

    # Display the welcome screen
    display_header("COUNTDOWN")

    print("\nWelcome to Countdown!")
    print(f"Your goal is to disable all {len(components)} four components")
    print("by correctly answering math questions.")

    print("\nHOW TO PLAY")
    print("- Each player starts with 100 health and 0 points.")
    print("- Choose a component to disable each round.")
    print("- Correct answers disable components and earn points.")
    print("- Incorrect or late answers cause health damage.")
    print("- Higher risk means more points but more damage.")
    print("- Some components require others to be disabled first.")
    print("- Questions become harder after each round.")
    print(f"- You have {round_seconds} seconds to answer each question.")
    print(f"- The game lasts a maximum of {max_rounds} rounds.")
    print("- Your time is checked when you submit your answer.")

    print("\nThe final rankings are based on completion,")
    print("score, remaining health, and total answer time.")

    input("\nPress Enter to start the game...")

    # Set up players
    count = choose_number("Number of players (1-4): ", 1, 4)

    players = []
    names = []

    for i in range(count):
        while True:
            name = input(f"Player {i + 1} name: ").strip()

            if name != "" and name.lower() not in names:
                names.append(name.lower())
                break

            print("Enter a unique, nonempty name.")

        players.append(Player(name, components, rules))

    recent_questions = []

    # Main gameplay loop
    for round_number in range(1, max_rounds + 1):

        active_players = []

        # Find players who can still play
        for player in players:
            if player.can_play():
                active_players.append(player)

        if len(active_players) == 0:
            break

        display_header(f"ROUND {round_number}")

        # Generate questions for the current round
        questions = build_challenge_plan(
            round_number,
            recent_questions,
            len(active_players)
        )

        attempts = []
        selected_components = {}

        # Give each active player a question
        for i in range(len(active_players)):

            player = active_players[i]
            question = questions[i]
            name = player.name

            print("\n" + "-" * 48)
            print(f"PLAYER: {name}")
            print("-" * 48)

            print(f"\nHealth: {player.health}/100")
            print(f"Score:  {player.score}")

            # Find available components
            available = player.get_available_components()

            # Display component progress
            display_components(player, available)

            print("\nAVAILABLE COMPONENTS")

            for j in range(len(available)):
                component = available[j]

                print(f"{j + 1}. {component['id']} (risk {component['risk']})")
            
            # Allow the player to select a component
            choice = choose_number(
                "\nChoose component: ",
                1,
                len(available)
            )

            component = available[choice - 1]
            selected_components[name] = component

            # Display the question and measure time
            input("Press Enter when ready...")

            start = time.monotonic()

            raw = input(
                f"\nQUESTION: {question['left']} {question['operator']} {question['right']} = "
            )

            elapsed = time.monotonic() - start

            try:
                answer = int(raw)

            except ValueError:
                answer = None

            # Store the player's attempt
            attempt = {
                "player_id": name,
                "answer": answer,
                "expected": question["answer"],
                "elapsed_seconds": elapsed
            }

            attempts.append(attempt)

            player.total_time += elapsed

            recent_questions.append((
                question["operator"],
                question["left"],
                question["right"]
            ))

        # Judge all player attempts
        results = judge_player_attempts(
            attempts,
            round_seconds
        )

        display_header(f"ROUND {round_number} RESULTS")

        # Apply rewards and penalties
        for i in range(len(active_players)):

            player = active_players[i]
            name = player.name

            status = results[name]["status"]
            component = selected_components[name]

            if status == "correct":
                outcome_status = "success"
            else:
                outcome_status = status

            outcome = {
                "component_id": component["id"],
                "risk": component["risk"],
                "status": outcome_status
            }

            # Store previous health and score
            previous_health = player.health
            previous_score = player.score

            # Update the player's information
            player.apply_effects(outcome)

            # Calculate rewards and penalties
            points_earned = player.score - previous_score
            health_lost = previous_health - player.health

            # Display round results
            print("\n" + "-" * 48)
            print(f"RESULTS FOR {name}")
            print("-" * 48)

            print(f"\nComponent: {component['id']}")

            if status == "correct":
                print("[SUCCESS] Component disabled!")

            elif status == "timed_out":
                print("[TIMEOUT] Time expired!")

            elif status == "no answer":
                print("[FAILED] No valid answer submitted.")

            else:
                print("[FAILED] Incorrect answer!")

            print(f"\nCorrect answer: {attempts[i]['expected']}")
            print(f"Time taken:     {attempts[i]['elapsed_seconds']:.2f}s")
            print(f"Points earned:  +{points_earned}")
            print(f"Health lost:    {health_lost}")

            print(f"\nHealth:   {player.health}/100")
            print(f"Score:    {player.score}")
            print(f"Progress: {len(player.disabled_ids)}/{len(components)}")

            # Check if the player can continue
            check_player_status(player)

    # Set the completion target for each player
    completion_targets = {}

    for player in players:
        completion_targets[player.name] = len(components)

    # Convert Player objects into dictionaries
    player_data = []

    for player in players:
        player_data.append(player.to_dict())

    # Calculate final standings
    standings = calculate_standings(
        player_data,
        completion_targets
    )

    display_header("FINAL STANDINGS")

    winners = []

    # Display final standings
    for record in standings:

        for player in players:

            if player.name == record["name"]:

                print(f"\n#{record['rank']} {record['name']}")
                print(f"Score: {player.score} | Health: {player.health}")
                print(f"Completed: {record['completed']}")
                print(f"Time: {player.total_time:.2f}s")

                break

        if record["rank"] == 1:
            winners.append(record["name"])

    print("\nWinner(s): " + ", ".join(winners))


if __name__ == "__main__":
    try:
        
        while True:
            
            main()
            
            if not play_again():
                
                print("\nThanks for playing Countdown!")
                break

    except (KeyboardInterrupt, EOFError):
        print("\nGame exited.")
