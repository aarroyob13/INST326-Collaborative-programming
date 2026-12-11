import re 

def resolve_player_effects(player_state, outcomes, rules):
    """Apply sequential rewards and penalties to a player state.

    Args:
        player_state (dict): Current 'health' (int), 'score' (int),
            and 'disabled_ids' (set[str]) for one player.
        outcomes (list[dict]): Ordered component-attempt outcomes
            with 'component_id' (str), 'status' (str), 'risk' (int).
        rules (dict): Numeric point and damage values by outcome.

    Returns:
        dict: Updated player state with bounded health, total
            score, and disabled component IDs.

    Raises:
        ValueError: If state or outcome records are inconsistent.
        
    Author: Nebyu Gizaw
    Techniques: Conditional expressions, regular expressions.
    """
    # It validate input types
    if not isinstance(player_state, dict) or not isinstance(outcomes, list) or not isinstance(rules, dict):
        raise ValueError("State or outcome records are inconsistent.")
    # It validate required keys in player_state
    if "health" not in player_state or "score" not in player_state or "disabled_ids" not in player_state:
        raise ValueError("State records are inconsistent.")
    
    health = player_state["health"]
    score = player_state["score"]
    disabled_ids = player_state["disabled_ids"]

    # It checks health, score, and disabled_ids
    if not isinstance(health, int) or isinstance(health, bool) or not isinstance(score, int) or isinstance(score, bool):
        raise ValueError("State records are inconsistent.")
    if not isinstance(disabled_ids, set):
        raise ValueError("State records are inconsistent.")

    # It creates a copy to avoid mutating the original set
    update_disabled_ids = set(disabled_ids) 
    # Get point and damage rules
    points_success = rules.get("success_points", 50)
    points_failure = rules.get("failure_damage", 20)
    # Iterate through each outcome and apply effects
    for outcome in outcomes:
        # It validates outcome structure
        if not isinstance(outcome, dict):
            raise ValueError("Outcome records are inconsistent.")

        if "component_id" not in outcome or "status" not in outcome or "risk" not in outcome:
            raise ValueError("Outcome records are inconsistent.")

        id_component = outcome["component_id"]
        status = outcome["status"]
        risk = outcome["risk"]

        # It checks if id_component is a non empty string
        if not isinstance(id_component, str) or not id_component:
            raise ValueError("Outcome records are inconsistent.")
        # It checks that id_component contains a least one character 
        if not re.search(r".+", id_component):
            raise ValueError("Outcome records are inconsistent.")
        # It checks if status is a string and risk is a non negative integer
        if not isinstance(status, str) or not isinstance(risk, int) or isinstance(risk, bool) or risk < 0:
            raise ValueError("Outcome records are inconsistent.")

        # It updates the player state based on the outcome
        if status == "success":
            score += points_success * risk
            update_disabled_ids.add(id_component)
        elif status in ("failure", "wrong", "timed_out", "no answer"):
            health -= points_failure * risk
        else:
            raise ValueError("Outcome records are inconsistent.")
    
    # It is a conditional expression that keeps health to [0, 100] range
    health = 0 if health < 0 else 100 if health > 100 else health

    # Return the updated player state
    return {
        "health": health,
        "score": score,
        "disabled_ids": update_disabled_ids
    }
