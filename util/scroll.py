import colorsys
import time

from util.firework import COLUMNS, led_at

LETTER_WIDTH = 6  # 5 pixels and a gap

# shortcut: only the letters of "HAPPY NEW YEAR", add more for other texts
FONT = {
    ' ': ['     '] * 7,
    'A': [' ### ', '#   #', '#   #', '#####', '#   #', '#   #', '#   #'],
    'E': ['#####', '#    ', '#    ', '#### ', '#    ', '#    ', '#####'],
    'H': ['#   #', '#   #', '#   #', '#####', '#   #', '#   #', '#   #'],
    'N': ['#   #', '##  #', '##  #', '# # #', '#  ##', '#  ##', '#   #'],
    'P': ['#### ', '#   #', '#   #', '#### ', '#    ', '#    ', '#    '],
    'R': ['#### ', '#   #', '#   #', '#### ', '# #  ', '#  # ', '#   #'],
    'W': ['#   #', '#   #', '#   #', '# # #', '# # #', '## ##', '#   #'],
    'Y': ['#   #', '#   #', ' # # ', '  #  ', '  #  ', '  #  ', '  #  '],
}


def render_text(text, offset):
    pixels = {}
    for x in range(COLUMNS):
        letter, column = divmod(x + offset, LETTER_WIDTH)
        if not 0 <= letter < len(text) or column == LETTER_WIDTH - 1:
            continue
        # not full brightness, to not overload the power supply (see MAX_LIGHT)
        color = tuple(int(150 * c) for c in colorsys.hsv_to_rgb(letter * 0.15 % 1, 1, 1))
        for row, line in enumerate(FONT[text[letter]]):
            if line[column] == '#':
                pixels[led_at(x, 8 - row)] = color
    return pixels


def scroll(strip, text):
    for offset in range(-COLUMNS, len(text) * LETTER_WIDTH):
        for led, rgb in render_text(text, offset).items():
            strip.set_pixel(led, rgb)
        strip.show()
        time.sleep(0.12)
