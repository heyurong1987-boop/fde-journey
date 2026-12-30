def word_freq(text):
    counts = {}
    for word in text.lower().split():
        # TODO 1: 把 word 的次数加 1 存回 counts
        counts[word] = counts.get(word, 0) + 1
    # TODO 2: 返回 counts
    return counts

try:
    result = word_freq("AI helps people AI builds tools people trust")
    for word, count in sorted(result.items()):
        print(word, count)
except Exception as e:
    # TODO 3: 打印出错信息，格式：出错了: <错误>
    print("出错了:", e)
