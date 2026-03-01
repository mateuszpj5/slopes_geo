import math
h1 = 280
h2 = 277
long = 5
perc = (h1-h2)/long
rad = math.atan(perc)
print(f'rad: {rad}\ndeg: {(rad*180)/math.pi}\npercent: {perc*100}%')
