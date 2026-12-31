import datetime
import time

from strip import WS2812b
from util import hour_ein, hours, minutes, dots, word_es, word_ist
from util.countdown import draw_number, is_countdown
from util.firework import firework, is_new_year
from util.scroll import scroll
from util.swiss_cross import draw_swiss_cross, is_swiss_national_day_hour
from util.wifi import check_wifi

light_sensor_pin = 40


def get_leds(now):
    hour = now.hour
    minute = now.minute // 5 * 5

    if minute > 20:
        hour += 1
    hour %= 12

    # show "ein uhr" and not "eins uhr"
    hour_leds = hour_ein if minute == 0 and hour == 1 else hours[hour]

    return word_es + word_ist + hour_leds + minutes[minute] + dots.get(now.minute % 5, [])


def draw_words(strip, now):
    for led in get_leds(now):
        strip.set_pixel(led)
    strip.show()


def main():
    import RPi.GPIO as GPIO

    GPIO.setmode(GPIO.BOARD)
    GPIO.setup(light_sensor_pin, GPIO.IN)

    strip = WS2812b()
    check_wifi(strip)

    last_state = None
    while True:
        time.sleep(1 - time.time() % 1)  # wake up right at the next second
        strip.is_environment_bright = GPIO.input(light_sensor_pin) != GPIO.HIGH

        now = datetime.datetime.now()
        if is_countdown(now):
            draw_number(strip, 60 - now.second)
            continue

        if is_swiss_national_day_hour(now):
            draw_swiss_cross(strip)
            continue

        if is_new_year(now):
            end = time.time() + 60 - now.second
            scroll(strip, "HAPPY NEW YEAR")
            firework(strip, end - time.time())

        now = datetime.datetime.now()
        state = (now.hour, now.minute, strip.is_environment_bright)
        if state != last_state:
            draw_words(strip, now)
            last_state = state


if __name__ == "__main__":
    main()
