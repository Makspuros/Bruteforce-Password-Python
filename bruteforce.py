import itertools 
import string

target_password = "abc"

characters = string.ascii_lowercase

for length in range(1, 5):
    for guess in itertools.product(characters, repeat=length):
        guess = ''.join(guess)

        print("Trying:", guess)

        if guess == target_password:
              print("Password found:", guess)
              exit()