class Color(object):

    def __init__(self, r, g, b):
        self.r = r
        self.g = g
        self.b = b


class Strip(object):
    color_white_bright = Color(200, 200, 200)
    color_white_dark = Color(30, 30, 15)
    color_green = Color(0, 128, 0)
    color_red = Color(139, 0, 0)

    is_environment_bright = True

    def __init__(self):
        self.leds_currently_on = []
        self.leds_to_turn_on = []

    def set_pixel(self, led_nr, color=None):
        if not color:
            color = self.color_white_bright if self.is_environment_bright else self.color_white_dark
        self.leds_to_turn_on.append({"led_nr": led_nr, "r": color.r, "g": color.g, "b": color.b})

    def get_changes(self):
        return [x for x in self.leds_currently_on if x not in self.leds_to_turn_on], [x for x in self.leds_to_turn_on if x not in self.leds_currently_on]

    def show(self):
        raise NotImplementedError
