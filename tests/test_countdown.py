import datetime

from teststrip import TestStrip
from util.countdown import DIGITS, draw_number, is_countdown
from util.firework import COLUMNS, MAX_LIGHT, led_at

assert not is_countdown(datetime.datetime(2026, 12, 31, 23, 59, 49))
assert is_countdown(datetime.datetime(2026, 12, 31, 23, 59, 50))
assert is_countdown(datetime.datetime(2026, 12, 31, 23, 59, 59))
assert not is_countdown(datetime.datetime(2027, 1, 1, 0, 0, 0))
assert not is_countdown(datetime.datetime(2026, 12, 30, 23, 59, 55))

strip = TestStrip()
for number in range(10, 0, -1):
    draw_number(strip, number)
pictures = [["".join("#" if led_at(x, y) in frame else " " for x in range(COLUMNS)) for y in range(8, 1, -1)] for frame in strip.frames]
assert pictures[0] == [" ".join(rows) for rows in zip(DIGITS["1"], DIGITS["0"])]
assert pictures[1] == ["   " + row + "   " for row in DIGITS["9"]]
assert max(sum(sum(rgb) for rgb in frame.values()) for frame in strip.frames) <= MAX_LIGHT
print("ok")
