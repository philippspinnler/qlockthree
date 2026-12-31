# qlockthree

Word clock for a Raspberry Pi with 114 WS2812b LEDs (data on GPIO 18) and a light sensor (physical pin 40).

- Shows the time in German words, plus one corner dot per extra minute.
- Dims in a dark room.
- At startup, `WIFI` is red while waiting for a connection (at most 30 seconds) and green once connected.
- On January 1st at 00:00, it shows one minute of fireworks, then `HAPPY NEW YEAR` scrolls by.

Needs `RPi.GPIO` and `rpi_ws281x`. The LEDs need root:

```bash
sudo python3 qlockthree.py
```

Tests run without the hardware:

```bash
PYTHONPATH=. python3 tests/test_clock.py
PYTHONPATH=. python3 tests/test_firework.py
PYTHONPATH=. python3 tests/test_scroll.py
```
