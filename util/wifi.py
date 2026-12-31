import socket
import time

from util import mapping


def is_connected():
    try:
        socket.create_connection(("www.google.com", 443), 2).close()
        return True
    except socket.error:
        return False


def check_wifi(strip, seconds=30):
    # after booting, the wifi may need a moment: red while waiting, green once connected
    end = time.time() + seconds
    connected = is_connected()
    while not connected and time.time() < end:
        show_wifi(strip, strip.color_red)
        time.sleep(1)
        connected = is_connected()

    show_wifi(strip, strip.color_green if connected else strip.color_red)
    time.sleep(3)


def show_wifi(strip, color):
    for led in mapping.word_wifi:
        strip.set_pixel(led, color)
    strip.show()
