from typing import TypedDict,List


class Temp_convert(TypedDict):
    temp_celcius: float
    temp_fahrenheit: float
    label: str


def c_to_f(state : Temp_convert) -> Temp_convert:
    temp_celcius = state['temp_celcius']
    temp_fahrenheit = temp_celcius * 9/5 + 32
    state['temp_fahrenheit'] = temp_fahrenheit
    return state