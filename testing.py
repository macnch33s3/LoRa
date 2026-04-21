import RPi.GPIO as GPIO

GPIO.setmode(GPIO.BCM)
func = GPIO.gpio_function(pin)
