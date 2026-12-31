import datetime

from teststrip import TestStrip
from util.firework import COLUMNS, MAX_LIGHT, RISE_SECONDS, ROWS, firework, is_new_year, led_at, render

leds = [led_at(x, y) for x in range(COLUMNS) for y in range(ROWS)]
assert sorted(leds + [0, 11, 102, 113]) == list(range(114))
assert [led_at(0, 9), led_at(1, 9)] == [10, 12]  # "es", top left
assert [led_at(8, 0), led_at(9, 0), led_at(10, 0)] == [82, 101, 103]  # "uhr", bottom right

assert is_new_year(datetime.datetime(2027, 1, 1, 0, 0, 0))
assert is_new_year(datetime.datetime(2027, 1, 1, 0, 0, 29))
assert not is_new_year(datetime.datetime(2027, 1, 1, 0, 0, 30))
assert not is_new_year(datetime.datetime(2026, 12, 31, 23, 59, 59))
assert not is_new_year(datetime.datetime(2027, 1, 2, 0, 0, 0))

many = [{'x': x, 'y': 5, 'rgb': (1, 1, 1), 'start': 0} for x in range(COLUMNS)]
assert 0 < sum(sum(rgb) for rgb in render(many, 0.5).values()) <= MAX_LIGHT

rocket = [{'x': 4, 'y': 8, 'rgb': (1, 0, 0), 'start': RISE_SECONDS}]
assert render(rocket, 0) == {led_at(4, 0): [255, 255, 255]}
assert render(rocket, RISE_SECONDS - 0.001) == {led_at(4, 8): [255, 255, 255], led_at(4, 7): [40, 40, 40]}
assert render(rocket, RISE_SECONDS) == {led_at(4, 8): [255, 0, 0]}


class CountingStrip(TestStrip):
    frames = 0

    def show(self):
        assert all(0 <= led[c] <= 255 for led in self.leds_to_turn_on for c in 'rgb')
        self.frames += 1
        super(CountingStrip, self).show()


strip = CountingStrip()
firework(strip, 5)
print("ok, %d frames per second" % (strip.frames / 5))
