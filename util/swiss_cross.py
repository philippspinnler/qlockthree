from util.firework import led_at

LED_COUNT = 114  # including the corner dots


def is_swiss_national_day_hour(now):
    return (now.month, now.day, now.minute) == (8, 1, 0)


def draw_swiss_cross(strip):
    # so many leds are on that full brightness would overload the power supply (see MAX_LIGHT)
    red, white = ((80, 0, 0), (65, 65, 65)) if strip.is_environment_bright else ((30, 0, 0), (20, 20, 20))
    for led in range(LED_COUNT):
        strip.set_pixel(led, red)
    for a in range(-3, 4):
        for b in range(-1, 2):
            strip.set_pixel(led_at(5 + a, 4 + b), white)
            strip.set_pixel(led_at(5 + b, 4 + a), white)
    strip.show()
