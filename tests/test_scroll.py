from teststrip import TestStrip
from util import scroll
from util.firework import COLUMNS, MAX_LIGHT, ROWS, led_at

TEXT = "HAPPY NEW YEAR"


def picture(frame):
    return ["".join("#" if led_at(x, y) in frame else " " for x in range(COLUMNS)) for y in reversed(range(ROWS))]


assert picture(scroll.render_text(TEXT, 0))[1:8] == [h + " " + a for h, a in zip(scroll.FONT["H"], scroll.FONT["A"])]

scroll.time.sleep = lambda seconds: None
strip = TestStrip()
scroll.scroll(strip, TEXT)
assert strip.frames[0] == {} and len(strip.frames[1]) == 7  # the H enters on the right
assert max(sum(sum(rgb) for rgb in frame.values()) for frame in strip.frames) <= MAX_LIGHT
print("ok")
