from strip import Strip


class TestStrip(Strip):

    def __init__(self):
        super(TestStrip, self).__init__()
        self.frames = []

    def show(self):
        self.frames.append(self.leds)
        self.leds = {}
