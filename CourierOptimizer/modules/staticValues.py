def getPriorityWeight(listItem):
    weight = 0

    match listItem['priority']:
            case 'low':
                weight = 1.2
            case 'medium':
                weight = 1
            case'high':
                weight = 0.6
            case _:
                print("No valid priority found")

    return weight

def getModeValues(mode):
    """Get the values connected to the different modes of transport  """
    speed = 0 # km/h
    cost = 0 # NOK/km
    co2 = 0 # g/km
    # normalize input
    if mode is None:
        mode = ''
    mode_key = str(mode).lower()

    match mode_key:
        case 'car':
            speed = 50.0 # km/h
            cost = 4.0 # NOK/km
            co2 = 120.0 # g/km
        case 'bike':
            speed = 15.0 # km/h
            cost = 0.0 # NOK/km
            co2 = 0.0 # g/km
        case 'walk' | 'walking':
            speed = 5.0 # km/h
            cost = 0.0 # NOK/km
            co2 = 0.0 # g/km
        case _:
            # Unknown mode: log and return defaults (0,0,0)
            try:
                import logging
                logging.warning(f"Unknown mode '{mode}'; returning zeros for speed/cost/co2")
            except Exception:
                pass

    return speed, cost, co2

def modeForObjective(objective):
    pass