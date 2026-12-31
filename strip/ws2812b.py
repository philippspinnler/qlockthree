from .strip import Strip

LED_COUNT = 114
LED_PIN = 18  # GPIO pin connected to the pixels (18 uses PWM!)


class WS2812b(Strip):

    def __init__(self):
        super(WS2812b, self).__init__()

        try:
            from rpi_ws281x import Adafruit_NeoPixel, ws
        except ImportError:  # version 1.0.0 for Python 2 has other module names
            from neopixel import Adafruit_NeoPixel
            import _rpi_ws281x as ws

        # WS2812b expect green first, version 1.0.0 sends red first by default
        self.strip = Adafruit_NeoPixel(LED_COUNT, LED_PIN, strip_type=ws.WS2811_STRIP_GRB)
        self.strip.begin()

    def show(self):
        for led in range(LED_COUNT):
            self.strip.setPixelColorRGB(led, *self.leds.get(led, (0, 0, 0)))
        self.strip.show()
        self.leds = {}
