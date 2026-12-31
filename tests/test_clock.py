import datetime

from qlockthree import draw_words, get_leds
from teststrip import TestStrip
from util import *
from util import wifi


def at(hour, minute):
    return sorted(get_leds(datetime.datetime(2026, 1, 1, hour, minute)))


def leds(*words):
    return sorted(sum(words, word_es + word_ist))


assert at(0, 0) == leds(hour_zwoelf, word_uhr)
assert at(1, 0) == at(13, 0) == leds(hour_ein, word_uhr)
assert at(1, 5) == leds(minute_fuenf, word_nach, hour_eins)
assert at(9, 20) == leds(minute_zwanzig, word_nach, hour_neun)
assert at(9, 25) == leds(minute_fuenf, word_vor, minute_halb, hour_zehn)
assert at(12, 30) == leds(minute_halb, hour_eins)
assert at(23, 59) == leds(minute_fuenf, word_vor, hour_zwoelf, dots[4])
for minute in range(24 * 60):
    assert all(0 <= led < 114 for led in at(minute // 60, minute % 60))

# only changed leds are updated, and all of them when the brightness changes
strip = TestStrip()
draw_words(strip, datetime.datetime(2026, 1, 1, 10, 0))
draw_words(strip, datetime.datetime(2026, 1, 1, 10, 1))
assert [[led["led_nr"] for led in change] for change in strip.last_changes] == [[], [dot_top_left]]
strip.is_environment_bright = False
draw_words(strip, datetime.datetime(2026, 1, 1, 10, 1))
assert len(strip.last_changes[1]) == len(at(10, 1))


# wifi: red until connected, then green
class WifiStrip(TestStrip):
    colors = []

    def show(self):
        led = self.leds_to_turn_on[0]
        self.colors.append((led["r"], led["g"], led["b"]))
        super(WifiStrip, self).show()


answers = [False, False, True]
wifi.is_connected = lambda: answers.pop(0)
wifi.time.sleep = lambda seconds: None
wifi.check_wifi(WifiStrip())
assert WifiStrip.colors == [(139, 0, 0), (139, 0, 0), (0, 128, 0)]
print("ok")
