''' Fibonacci-series-iterable
"Chris Coggins"
Dec 7 2026
fibonacci_iterable.py

this file will generate a list of the fibonacci numbers sequence for a given number

eg:
fibonacci(10)
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
'''

class Fibonacci:
    def __init__(self, number):
       self.number = number
       if not isinstance(number, (int, float)) or isinstance(number, bool):   # Verify the amount Passed is a Numeric
            raise TypeError(f"Expected a numeric value")            # Raise a type Error if not Numeric
       self.index = 0                                               # set the initial Index Value
       self.current = 0                                             # set the initial array value
       self.next = 1
    def __iter__(self):                                             # define the class as an iterable
        return self                                                 # return the iterable

    def __next__(self):                                             # define the next parameter
        if self.index > self.number:                                     # Implement the Stop iteration
            raise StopIteration

        number = self.current                                             # set the output to equal the input
        self.current, self.next = self.next, self.current + self.next     # implement the fibonacci calculation: first number current = Next, and second number Next = current plus next
        self.index += 1                                                   # increment the index for the next iteration
        #print(f'iteration{self.index} = {self.current},{self.next}')      # debug print statement
        return number                                                     # return the output for the next iteration


# main section of code
def main():
    fibonacci1 = iter(Fibonacci(25))            #call the Fibonacci iterator
    print(list(fibonacci1))                    #Print the Fibonacci series as a list

if __name__ == '__main__':
    main()
