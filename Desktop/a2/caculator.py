from operator import add, sub

class caculator:
    def add(self, a, b):
        return add(a, b)
    

    def by(self, a, b):
        return a * b

p =  caculator()

print(p.add(4, 3))
print(p.sub(5, 2))
print(p.by(6, 7))