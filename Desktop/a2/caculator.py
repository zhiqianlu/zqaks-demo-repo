from operator import add, sub


class caculator:
    def add(self, a, b):
        return add(a, b)
    
    
    def sub(self, a, b):
        return sub(a, b)
    
    
    
p =  caculator()

print(p.add(2, 3))
print(p.sub(5, 2))