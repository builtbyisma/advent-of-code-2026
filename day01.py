input = [int(line.strip()) for line in open("day01_input.txt")]
repetitions = {}

for i in input:
    repetitions.update({i: repetitions.get(i, 0) + 1})

print(dict(sorted(repetitions.items(), key=lambda item: item[1])))