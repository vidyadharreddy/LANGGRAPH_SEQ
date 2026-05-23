from .convert import Temp_convert


def label_temperature(state : Temp_convert) -> Temp_convert:
    temp_fahrenheit = state['temp_fahrenheit']
    if temp_fahrenheit < 32:
        state['label'] = 'freezing'
    elif temp_fahrenheit < 50:
        state['label'] = 'cold'
    elif temp_fahrenheit < 85:
        state['label'] = 'mild'
    elif temp_fahrenheit < 102:
        state['label'] = 'HOT'
    else:
        state['label'] = 'Dangerously HOT'
    return state