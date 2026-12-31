import colorsys
import time

from util.firework import COLUMNS, led_at

# shortcut: only the letters of "HAPPY NEW YEAR", add more for other texts
FONT = {
    ' ': ['  '] * 5,
    'A': [' # ', '# #', '###', '# #', '# #'],
    'E': ['###', '#  ', '## ', '#  ', '###'],
    'H': ['# #', '# #', '###', '# #', '# #'],
    'N': ['#  #', '## #', '# ##', '#  #', '#  #'],
    'P': ['## ', '# #', '## ', '#  ', '#  '],
    'R': ['## ', '# #', '## ', '# #', '# #'],
    'W': ['#   #', '#   #', '# # #', '# # #', ' # # '],
    'Y': ['# #', '# #', ' # ', ' # ', ' # '],
}


def get_columns(text):
    columns = []
    for index, letter in enumerate(text):
        # not full brightness, to not overload the power supply (see MAX_LIGHT)
        color = tuple(int(200 * c) for c in colorsys.hsv_to_rgb(index * 0.15 % 1, 1, 1))
        columns += [(color, column) for column in zip(*FONT[letter])] + [(color, '')]
    return columns


def render_text(columns, offset):
    pixels = {}
    for x in range(COLUMNS):
        if 0 <= x + offset < len(columns):
            color, column = columns[x + offset]
            for row, pixel in enumerate(column):
                if pixel == '#':
                    pixels[led_at(x, 7 - row)] = color
    return pixels


def scroll(strip, text):
    columns = get_columns(text)
    for offset in range(1 - COLUMNS, len(columns)):
        for led, rgb in render_text(columns, offset).items():
            strip.set_pixel(led, rgb)
        strip.show()
        time.sleep(0.1)
