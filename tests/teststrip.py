from strip import Strip


class TestStrip(Strip):

    def show(self):
        self.last_changes = self.get_changes()
        self.leds_currently_on = self.leds_to_turn_on
        self.leds_to_turn_on = []
