
# INST326-Collaborative-programming

## Countdown — Team Tellurium (The Debuggers)

### Overview

Our game is called Countdown and is based around a bomb where players must disable its individual components by correctly answering randomly generated math equations. As the rounds progress, the math equations become more difficult.

Countdown allows one to four players to participate in a turn-based game. Each player starts with 100 health, zero points, and no disabled components. The players must strategically select which components to disable based on their risk, requirements, and current health.

Each player has 15 seconds to answer a math equation. If a player answers incorrectly, submits an invalid answer, or exceeds the time limit, they will lose health based on the risk of the selected component.

A scoreboard keeps track of each player's health, disabled components, total points, and total answer time. Final rankings are based on whether the player has disabled all components, followed by their score, remaining health, and total answer time.

### Team Members

- Angel Arroyo Buitrago
- Nathan Londres
- Pamela Awobajo
- Nebyu Gizaw
- Chigozie Uwandu

### Purpose of Each File

#### main.py

This file serves as the main file for Countdown. It brings together the individual algorithms developed by our team and manages the overall gameplay.

The file handles player initialization, round progression, user input, component selection, question timing, round results, and final standings.

It also contains the Player class, which represents each individual player and manages their health, score, disabled components, and total answer time. The class contains methods that determine whether a player can continue and apply rewards and penalties to their current state.

The file also loads the game configuration from config.json.

#### challenge_plan.py

This file generates the math equations that players receive throughout the game. The difficulty increases based on the current round number.

The algorithm generates addition, subtraction, and multiplication questions while prioritizing questions that have not already been used. Addition and multiplication questions with reversed operands are treated as the same question to reduce repetition.

Previously used questions are reused when there are not enough fresh questions available.

#### components.py

This file determines which components are available to each player based on their current health, previously disabled components, and component requirements.

Each component contains four attributes:

- ID: Identifies each individual component.
- Requirements: Components that must be disabled before another component becomes available.
- Risk: Determines the number of points earned or the amount of health lost.
- Minimum health: Determines whether a player has enough health to attempt a component.

For example, the Control component is not available until the player disables the Power component.

Available components are sorted by risk and then alphabetically by their ID.

#### judge_player_attempts.py

This file evaluates each player's answer independently. It determines whether the answer is correct, incorrect, invalid, or submitted after the time limit.

The results are returned to the main program, where rewards and penalties are applied to each player.

#### generate_player_performance_report

This file evaluates each player's performance across multiple rounds. It calculates accuracy, counts correct, incorrect, and timed-out answers, and determines average response time and overall performance rating.

The results are returned to the main program, where players can review their performance and identify their strongest and weakest rounds.

#### resolveplayereffects.py

This file determines how a player's health, score, and disabled components change based on the outcome of their attempt.

A successful attempt awards points and disables the selected component. An unsuccessful attempt reduces the player's health based on the component's risk.

The algorithm also ensures that player health remains between 0 and 100.

#### calculate_standings.py

This file calculates the final rankings of all players.

Players are ranked based on completion of all components, total score, remaining health, and total answer time. Players with identical results share the same rank.

#### config.json

This file contains the game configuration, including component definitions, component requirements, risk levels, minimum health requirements, scoring rules, health penalties, the time limit, and the maximum number of rounds.

Separating the configuration from the Python code allows game settings to be modified without changing the overall gameplay logic.

#### test_components.py

This file contains unit tests for the component selection algorithm. The tests cover component filtering, sorting, minimum health requirements, and component dependencies.

#### .gitignore

This file prevents unnecessary files, such as Python cache files, virtual environments, and operating system files, from being tracked in the repository.

#### README.md

This file contains the project documentation, including the purpose of each file, gameplay instructions, bibliography, and individual contributions.

### Running Countdown

Countdown requires Python 3 and uses Python's standard library. No additional packages are required.

Open a terminal and navigate to the directory containing the Countdown repository. Make sure config.json is located in the same directory as main.py.

Run the following command (This is for Mac software only.  If you are running Window, enter python and don't include the three):

```bash
python3 main.py
```

The game will display a welcome screen and instructions before beginning.

### Playing Countdown

Upon running the main.py file, players will be greeted with instructions explaining how the game works and how to win.

Before the game begins, the user selects how many players, from one to four, will participate in Countdown. Each player then enters a unique name.

Each player starts with:

- 100 health
- 0 points
- 0 disabled components

During each round, players take turns selecting an available component and answering a math equation associated with their attempt.

After selecting a component, the player presses Enter when ready. The player then has 15 seconds to submit an integer answer. The time limit is evaluated when the player submits their answer.

After all active players have completed their attempts, the round results display the correct answer, time taken, points earned, health lost, and updated player information.

### Component Requirements

Each component will display one of the following statuses:

- AVAILABLE: The player can attempt the component.
- LOCKED: The player does not meet the component's requirements or minimum health.
- DISABLED: The player has successfully completed the component.

### Scoring and Penalties

Points and health penalties are calculated based on the risk of the selected component.

A player must answer correctly within the time limit to disable a component and receive points.

An incorrect answer, invalid answer, or late submission results in a health penalty. The component remains available for another attempt if the player continues to meet its requirements.

The component requirements, scoring rules, time limit, and maximum number of rounds described above are based on the default configuration in config.json.

### Ending the Game

Countdown lasts a maximum of eight rounds under the default configuration.

A player stops participating in additional rounds when they:

- Successfully disable all four components.
- Run out of health.
- No longer meet the requirements of any remaining component.

The game ends when all players can no longer continue or when the maximum number of rounds has been reached.

The final standings are determined in the following order:

1. Completion of all components.
2. Highest total score.
3. Highest remaining health.
4. Lowest total answer time.

Players with identical results share the same rank.

After the final standings are displayed, players have the option to play again or exit the game. Players can also exit the game by pressing Ctrl+C.

### Testing

The component selection unit tests can be executed using the following command:

```bash
python3 -m unittest test_components -v
```

The expected result is four passing unit tests.

The challenge generation algorithm was also manually tested to verify:

- Generation of the requested number of questions.
- Increasing difficulty between rounds.
- Identification of equivalent addition questions.
- Preservation of distinct subtraction questions.
- Avoidance of previously used questions when fresh questions are available.
- Validation of invalid round numbers.

The overall game was also manually tested to verify multiplayer functionality, component selection, scoring, health penalties, round progression, and final standings.

### Annotated Bibliography

Game code was made from scratch .

### Attribution

| __Method/function__ | __Primary author__ | __Techniques demonstrated__ |
| :---: | :---: | :---: |
| build_challenge_plan() | Angel Arroyo Buitrago | Sequence unpacking |
| main() | Angel Arroyo Buitrago | F-strings containing expressions |
| find_components() | Nathan Londres | Optional parameters and/or keyword arguments; use of a key function with list.sort() |
| resolve_player_effects() | Nebyu Gizaw | Conditional expressions; regular expressions |
| judge_player_attempts() | Pamela Awobajo | Conditional statements & Validations |
| generate_performance_report() | Pamela Awobajo | Conditional expressions & min() and max() key functions |
| calculate_standings() | Chigozie Uwandu | To be confirmed by author |
