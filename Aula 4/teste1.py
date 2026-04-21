import re

texto="Vai para a posição [3,6876]"

# \d+ matches one or more digits
numeros = re.findall(r'\d+', texto)

# Convert strings to integers
x = int(numeros[0])
y = int(numeros[1])

print(x)
print(y)