import random

upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
lower = "abcdefghijklmnopqrstuvwxyz"
numbers = "0123456789"
symbols = "@."

characters = upper + lower  + numbers + symbols
length = 6

password = "".join(random.sample(characters,length))
print(password)