from teststrip import TestStrip
from util import scroll
from util.firework import COLUMNS, MAX_LIGHT, ROWS, led_at

TEXT = "HAPPY NEW YEAR"


def picture(frame):
    return ["".join("#" if led_at(x, y) in frame else " " for x in range(COLUMNS)) for y in reversed(range(ROWS))]


columns = scroll.get_columns(TEXT)
assert picture(scroll.render_text(columns, 0))[2:7] == [" ".join(rows) for rows in zip(*(scroll.FONT[c] for c in "HAP"))]

scroll.time.sleep = lambda seconds: None
strip = TestStrip()
scroll.scroll(strip, TEXT)
assert len(strip.frames[0]) == 5  # the H enters on the right immediately
assert strip.frames[-1] == {}
assert max(sum(sum(rgb) for rgb in frame.values()) for frame in strip.frames) <= MAX_LIGHT
print("ok")
