text = input().split()

count_words = {}

for word in text:
    if word not in count_words:
        count_words[word] = 1
    else:
        count_words[word] += 1

sorted_words = sorted(count_words.items(),
                      key=lambda x: x[1],
                      reverse=True)

for item in sorted_words:
    word = item[0]
    count = item[1]

    print(word)