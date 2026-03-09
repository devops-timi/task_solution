import random
import psycopg2

Monday = ["GREEN", "YELLOW", "GREEN", "BROWN", "BLUE", "PINK", "BLUE", "YELLOW", "ORANGE", "CREAM", "ORANGE", "RED", "WHITE", "BLUE", "WHITE", "BLUE", "BLUE", "BLUE", "GREEN"]
Tuesday = ["ARSH", "BROWN", "GREEN", "BROWN", "BLUE", "BLUE", "BLEW", "PINK", "PINK", "ORANGE", "ORANGE", "RED", "WHITE", "BLUE", "WHITE", "WHITE", "BLUE", "BLUE", "BLUE"]
Wednesday = ["GREEN", "YELLOW", "GREEN", "BROWN", "BLUE", "PINK", "RED", "YELLOW", "ORANGE", "RED", "ORANGE", "RED", "BLUE", "BLUE", "WHITE", "BLUE", "BLUE", "WHITE", "WHITE"]
Thursday = ["BLUE", "BLUE", "GREEN", "WHITE", "BLUE", "BROWN", "PINK", "YELLOW", "ORANGE", "CREAM", "ORANGE", "RED", "WHITE", "BLUE", "WHITE", "BLUE", "BLUE", "BLUE", "GREEN"]
Friday = ["GREEN", "WHITE", "GREEN", "BROWN", "BLUE", "BLUE", "BLACK", "WHITE", "ORANGE", "RED", "RED", "RED", "WHITE", "BLUE", "WHITE", "BLUE", "BLUE", "BLUE", "WHITE"]

week = [Monday, Tuesday, Wednesday, Thursday, Friday]

all_colours = []

for day in week:
    for colour in day:
        all_colours.append(colour)

counts = {}
for colour in all_colours:
    if colour in counts:
        counts[colour] += 1
    else:
        counts[colour] = 1
print(counts)

# To get Most worn/mode
max_count = 0
most_worn = None

for colour in counts:
    if counts[colour] > max_count:
        max_count = counts[colour]
        most_worn = colour

#To get median
sorted_colours = sorted(all_colours)
median_colour = sorted_colours[len(sorted_colours) // 2]

# To get Variance
values = list(counts.values())

mean = sum(values) / len(values)

total = 0
for v in values:
    total += (v - mean) ** 2

variance = total / len(values)

# Probability of Randomly getting RED
red_count = counts["RED"]
total = sum(counts.values())

probability = red_count / total

# Create 4 digit number of 0s and 1s and convert to base 10
binary = ""

for i in range(4):
    binary += str(random.randint(0,1))

decimal = int(binary,2)

#Sum of first 50 Fibonnacci Numbers
a = 0
b = 1
total = 0

for i in range(50):
    total += a
    a, b = b, a + b


# Mean colour
print("The Mean colour is", most_worn)

# Most Worn Colour
print("Most worn colour is", most_worn)

# Median Colour
print("The Median colour is", median_colour)

# Variance
print("The Variance is", variance)

# Probability
print("Probability of red is", probability)

# 4 digit binary to Base 10
print("The Binary is", binary)
print("The Decimal is", decimal)

# Sum of first 50 Fibonacci Numbers
print("Sum of First 50 Fibonacci numbers is", total)

# To Save colours and frequencies to PostgreSQL
conn = psycopg2.connect(
    database="shirts",
    user="postgres",
    password="password",
    host="localhost",
    port="5432"
)

cur = conn.cursor()

for color, freq in counts.items():
    cur.execute(
        "INSERT INTO shirt_colors (color, frequency) VALUES (%s,%s)",
        (color, freq)
    )

conn.commit()
cur.close()
conn.close()