### INST326-Collaborative-programming

### Overview

Our game is called Count Down and it is based around a bomb where players must 
complete the bomb's component to disable the bomb.  The components are based
around random math equations that the player must complete.  As the round
progress, the math equation becomes harder.

Each component will have a 30 second count down, but this setting can be 
customized by the player.  If the time limits runs out, the current player is
penalize (losing health) while the opponents are given the opportunity to
complete more components.  Our group is still deciding on more penalties
for falling to disable a component within the time limit.

A scoreboard will be present keeping track of each players health, total 
disabled components, and total points.  Ranking would first be based on if the 
player has disabled all of the components, then by their points, and finaly
based on how fast the user has completed the math equation compared to their
opponents.

### Purpose of each file.

##### Components.py File:

Create component objects used to simulate the players disarming parts of the
bomb for our game.  Each components object are created into one list:

Component list = [
    component object({id, requirement, risk, minimum health})
    {...}
    {...}
]

Each components comes with an id, requirement, risk, and minimum health.

The id is used to keep track of each individual component object and whether to
enable or disable the component.  Id are disabled once the user completes a 
component during the game.

Requirments are an option for components object.  Commonly used to keep 
component objects hidden until previous components are completed.

Example: The control components is not avaliable for the player until they 
complete the power component.

Risk determines how much points or damage the player will receive.  Used in the
resolveplayereffects.py file.  Higher risk means more damage for incorrect
answers but great points received.

Minimum health determine which components are avaliable to the player.  If the
player's health is lower than the minimum, then the player is unable to 
complete the component.

Example: The final component of Countdown requires a minimum of 30 health.
If the player's health is less than 30, then they are out of the game.

##### test_components.py

A file used for testing the components.py class.  This include testing how the
components are sorted, testing the minimum health requirements and the required
components option.

### Running Countdown.

In your computer terminal (For Windows powershell) or VisualStudio Terminal, 
have your directory be in the folder where all of our python files from our 
Countdown repository is stored.

Next, you want to type in the following in the terminal:

python main.py

This will start the game after hitting enter in the terminal.

### Playing Countdown

Upon running the main.py file, you will be greeted with instructions on how the
game works and how to win.

Before the game begins.  The user has the option to insert how many players
(from 1-4) will be participating in Countdown.

After the amount of players are selected for the game, each player can insert
their name to keep track of their health, score, and the amount of component
they have completed.

Once the player has entered their name, each player would take turn disabling
a component of the bomb and completing a math problem associated with the 
component.  If the player wants to win Countdown, they must disable all of 
their components correctly and faster than their opponents.

### Annotated Bibliography



### Attribution

| __Method/function__ | __Primary author__ | __Techniques demonstrated__ |
| :---: | :---: | :---: | 
| avaliable.sort(key=lambda c: (c["risk"], c["id"])) | Nathan Londres | Use of a key function (with a lambda expression) with list.sort() |
| def find_components(components, disabled_ids = None, health = 0) | Nathan Londres | Use of optional parameters and/or keyword arguments |
| health = 0 if health < 0 else 100 if health > 100 else health | Nebyu Gizaw | Used a conditional expression |
| Import re \n If not re.search(r”.+”, id_componnent) | Nebyu Gizaw | Used regular expression |