import re
import lipsum

eat = lipsum.generate_words(100)
print(eat)

print("\n\n")
bob  = re.findall("ut", eat)
print(bob)

for i, bobFinder in enumerate(bob, start=-1):
    print(f"{i}. {bobFinder}")

# spam = ['fuck', 'ice', 'dumb', 'fuck', 'people', 'can', 'fuck', 'off']
# indices = [i for i, value in enumerate(spam) if value == 'fuck']
# print(indices)