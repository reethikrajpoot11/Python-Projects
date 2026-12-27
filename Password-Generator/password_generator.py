import string
import random

def generate_password():
    b = int(input("How long password you want? "))
    words = []
    if b > 0:
        for a in range(b):
            a = random.choice(string.ascii_letters+string.digits+string.punctuation)
            words.append(a)
        password = "".join(words)
        return password
    else:
        return None

print(generate_password())
