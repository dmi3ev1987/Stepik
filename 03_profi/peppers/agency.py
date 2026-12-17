import sys

news = [tuple(line.rstrip().split(' / ')) for line in sys.stdin]
category = news[-1][-1]
filtered = filter(lambda x: x[1] == category, news[:-1])
result = sorted(filtered, key=lambda x: (float(x[-1]), x[0]))
result = map(lambda x: x[0], result)

print(*result, sep='\n')
