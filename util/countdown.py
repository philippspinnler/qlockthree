import colorsys

from util.firework import led_at

DIGITS = {
    '0': [' ### ', '#   #', '#   #', '#   #', '#   #', '#   #', ' ### '],
    '1': ['  #  ', ' ##  ', '  #  ', '  #  ', '  #  ', '  #  ', ' ### '],
    '2': [' ### ', '#   #', '    #', '   # ', '  #  ', ' #   ', '#####'],
    '3': ['#### ', '    #', '    #', ' ### ', '    #', '    #', '#### '],
    '4': ['   # ', '  ## ', ' # # ', '#  # ', '#####', '   # ', '   # '],
    '5': ['#####', '#    ', '#### ', '    #', '    #', '#   #', ' ### '],
    '6': [' ### ', '#    ', '#    ', '#### ', '#   #', '#   #', ' ### '],
    '7': ['#####', '    #', '   # ', '   # ', '  #  ', '  #  ', '  #  '],
    '8': [' ### ', '#   #', '#   #', ' ### ', '#   #', '#   #', ' ### '],
    '9': [' ### ', '#   #', '#   #', ' ####', '    #', '    #', ' ### '],
}


def is_countdown(now):
    return (now.month, now.day, now.hour, now.minute) == (12, 31, 23, 59) and now.second >= 50


def draw_number(strip, number):
    color = tuple(int(200 * c) for c in colorsys.hsv_to_rgb(number * 0.3 % 1, 1, 1))
    left = 0 if number > 9 else 3
    for row, parts in enumerate(zip(*(DIGITS[digit] for digit in str(number)))):
        for x, pixel in enumerate(' '.join(parts)):
            if pixel == '#':
                strip.set_pixel(led_at(left + x, 8 - row), color)
    strip.show()
