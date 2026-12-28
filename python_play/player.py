# Load mixer, time and exit functions
from pygame import mixer, time
from sys import exit

def play_it(path):

	try:
		mixer.init()
		mixer.music.load(path)
		mixer.music.play()
		print('Press Ctrl+C to stop')

		# Wait for the track to finish without keeping the CPU busy
		clock = time.Clock()
		while mixer.music.get_busy():
			clock.tick(10)

	# Ctrl+C to stop playing
	except KeyboardInterrupt:
		exit(0)

	# error reporting code
	except Exception as error:
		print('Error: ' + repr(error))