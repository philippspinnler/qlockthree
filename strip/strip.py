class Strip(object):
    color_white_bright = (200, 200, 200)
    color_white_dark = (30, 30, 15)
    color_green = (0, 128, 0)
    color_red = (139, 0, 0)

    is_environment_bright = True

    def __init__(self):
        self.leds = {}

    def set_pixel(self, led_nr, color=None):
        if not color:
            color = self.color_white_bright if self.is_environment_bright else self.color_white_dark
        self.leds[led_nr] = color
