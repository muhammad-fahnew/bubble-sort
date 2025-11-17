data = ['V', 'P', 'K', 'U', 'E', 'L', 'N', 'C',
        'F', 'A', 'S', 'R', 'D', 'I', 'Y', 'H']
joineData = " " . join(data)
wordLengh = 4
word = ""

for i in range(wordLengh):
    letterIndex = 4 * i + 1
    word += data[letterIndex]

print("Base data : ", joineData)
print("Hidden  word : ", word)