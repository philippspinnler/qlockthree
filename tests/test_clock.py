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

strip = TestStrip()
draw_words(strip, datetime.datetime(2026, 1, 1, 10, 1))
strip.is_environment_bright = False
draw_words(strip, datetime.datetime(2026, 1, 1, 10, 2))
assert strip.frames == [dict.fromkeys(at(10, 1), (200, 200, 200)), dict.fromkeys(at(10, 2), (30, 30, 15))]

# wifi: red until connected, then green
answers = [False, False, True]
wifi.is_connected = lambda: answers.pop(0)
wifi.time.sleep = lambda seconds: None
strip = TestStrip()
wifi.check_wifi(strip)
assert strip.frames == [dict.fromkeys(word_wifi, color) for color in (strip.color_red, strip.color_red, strip.color_green)]
print("ok")
