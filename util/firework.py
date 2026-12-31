import colorsys
import math
import random
import time

from strip import Color

COLUMNS = 11
ROWS = 10
MAX_ROCKETS = 2
RISE_SECONDS = 1.2
BURST_SECONDS = 2.0

# the brightest time display adds up to about 15000 (25 leds * 3 * 200), stay below to not overload the power supply
MAX_LIGHT = 13000


def is_new_year(now):
    return (now.month, now.day, now.hour, now.minute) == (1, 1, 0, 0) and now.second < 30


def led_at(x, y):
    # columns alternate up and down, starting bottom left; the corner dots 0, 11 and 102 sit in between
    first = 1 + x * ROWS + (x > 0) + (x == COLUMNS - 1)
    return first + (y if x % 2 == 0 else ROWS - 1 - y)


def rocket_height(burst, now):
    # fast at launch, slowing down towards the explosion
    remaining = (burst['start'] - now) / RISE_SECONDS
    return int(round(burst['y'] * (1 - remaining ** 2)))


def render(bursts, now):
    rockets = [burst for burst in bursts if now < burst['start']]
    bursts = [burst for burst in bursts if now >= burst['start']]
    pixels = {}
    for x in range(COLUMNS):
        for y in range(ROWS):
            rgb = [0, 0, 0]
            for burst in bursts:
                age = (now - burst['start']) / BURST_SECONDS
                distance = math.hypot(x - burst['x'], y - burst['y'])
                light = max(0, 1 - abs(distance - age * 6)) * (1 - age)
                rgb = [c + 255 * light * b for c, b in zip(rgb, burst['rgb'])]
            pixels[led_at(x, y)] = [min(255, c) for c in rgb]

    for rocket in rockets:
        height = rocket_height(rocket, now)
        if height > 0:
            pixels[led_at(rocket['x'], height - 1)] = [40, 40, 40]
        pixels[led_at(rocket['x'], height)] = [255, 255, 255]

    scale = min(1, MAX_LIGHT / max(1.0, sum(sum(rgb) for rgb in pixels.values())))
    pixels = dict((led, [int(c * scale) for c in rgb]) for led, rgb in pixels.items())
    return dict((led, rgb) for led, rgb in pixels.items() if any(rgb))


def firework(strip, seconds=30):
    bursts = []
    next_burst = 0
    end = time.time() + seconds
    while time.time() < end:
        now = time.time()
        bursts = [burst for burst in bursts if now - burst['start'] < BURST_SECONDS]
        if len(bursts) < MAX_ROCKETS and now >= next_burst and now < end - RISE_SECONDS - BURST_SECONDS:
            bursts.append({
                'x': random.randint(1, COLUMNS - 2),
                'y': random.randint(3, ROWS - 2),
                'rgb': colorsys.hsv_to_rgb(random.random(), 1, 1),
                'start': now + RISE_SECONDS,
            })
            next_burst = now + random.uniform(1, 2)

        for led, rgb in render(bursts, now).items():
            strip.set_pixel(led, Color(*rgb))
        strip.show()
        time.sleep(0.03)
