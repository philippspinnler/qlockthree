from util.firework import COLUMNS, ROWS, led_at


def is_swiss_national_day_hour(now):
    return (now.month, now.day, now.minute) == (8, 1, 0)


def draw_swiss_cross(strip):
    # so many leds are on that full brightness would overload the power supply (see MAX_LIGHT)
    red, white = ((85, 0, 0), (75, 75, 75)) if strip.is_environment_bright else ((30, 0, 0), (20, 20, 20))
    for x in range(COLUMNS):
        for y in range(1, ROWS):  # the bottom row stays dark
            is_cross = (4 <= x <= 6 and 2 <= y <= 7) or (2 <= x <= 8 and 4 <= y <= 5)
            strip.set_pixel(led_at(x, y), white if is_cross else red)
    strip.show()
