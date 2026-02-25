
numbers = [1, 2, 3]
it = iter(numbers)

print(next(it))
print(next(it))


class MyIterator:
    def __init__(self, n):
        self.n = n
        self.i = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.i <= self.n:
            value = self.i
            self.i += 1
            return value
        else:
            raise StopIteration

for x in MyIterator(3):
    print(x)

def gen(n):
    for i in range(n):
        yield i

for x in gen(3):
    print(x)


g = (x * 2 for x in range(3))
for x in g:
    print(x)