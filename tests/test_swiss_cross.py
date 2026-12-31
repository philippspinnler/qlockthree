import datetime

from teststrip import TestStrip
from util.firework import MAX_LIGHT, led_at
from util.swiss_cross import draw_swiss_cross, is_swiss_national_day_hour

assert is_swiss_national_day_hour(datetime.datetime(2027, 8, 1, 0, 0, 0))
assert is_swiss_national_day_hour(datetime.datetime(2027, 8, 1, 23, 0, 59))
assert not is_swiss_national_day_hour(datetime.datetime(2027, 8, 1, 12, 1, 0))
assert not is_swiss_national_day_hour(datetime.datetime(2027, 8, 2, 0, 0, 0))

strip = TestStrip()
draw_swiss_cross(strip)
strip.is_environment_bright = False
draw_swiss_cross(strip)
bright, dark = strip.frames
assert len(bright) == len(dark) == 110
assert bright[led_at(5, 4)] == (75, 75, 75) and bright[led_at(0, 0)] == (85, 0, 0)
assert list(bright.values()).count((75, 75, 75)) == 26
assert sum(sum(rgb) for rgb in dark.values()) < sum(sum(rgb) for rgb in bright.values()) <= MAX_LIGHT
print("ok")
