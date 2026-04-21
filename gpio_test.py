import RPi.GPIO as GPIO

GPIO.setmode(GPIO.BCM)

func = GPIO.gpio_function(pin)

rx = GPIO.setup(14, GPIO.IN)
tx = GPIO.setup(15, GPIO.IN)

GPIO.setwarnings(False)
#GPIO.setup(channel, GPIO.IN)

GPIO.input(14)

GPIO.cleanup()

GPIO.RPI_INFO
GPIO.VERSION

#GPIO.setup(chan_list, GPIO.OUT)


