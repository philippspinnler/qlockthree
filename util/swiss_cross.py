from util.firework import led_at

# 9 x 9 pixels, because a symmetric cross needs an odd height and the clock has 10 rows
FLAG = [
    '#########',
    '###   ###',
    '###   ###',
    '#       #',
    '#       #',
    '#       #',
    '###   ###',
    '###   ###',
    '#########',
]


def is_swiss_national_day_hour(now):
    return (now.month, now.day, now.minute) == (8, 1, 0)


def draw_swiss_cross(strip):
    # so many leds are on that full brightness would overload the power supply (see MAX_LIGHT)
    red, white = ((100, 0, 0), (80, 80, 80)) if strip.is_environment_bright else ((30, 0, 0), (20, 20, 20))
    for row, line in enumerate(FLAG):
        for x, pixel in enumerate(line):
            strip.set_pixel(led_at(1 + x, 8 - row), red if pixel == '#' else white)
    strip.show()
