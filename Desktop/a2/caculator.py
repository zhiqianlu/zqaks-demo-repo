from operator import add, sub

# Define a calculator class
class caculator:
    # Method to add two numbers
    def add(self, a, b):
        return add(a, b)
    
    # Method to multiply two numbers
    def by(self, a, b):
        return a * b

    def sub(self, a, b):
        return sub(a, b)

p = caculator()  # Create an instance of the calculator

print(p.add(4, 3))    # Print the result of 4 + 3
print(p.sub(5, 2))    # Print the result of 5 - 2
print(p.by(6, 7))     # Print the result of 6 * 7