class StringReverser:
    def __init__(self, input_string):
        self.input_string = input_string

    def reverse_string(self):
        return self.input_string[::-1]

if __name__ == "__main__":
    user_input = input("enter a string: ")
    reverser = StringReverser(user_input)
    reversed_string = reverser.reverse_string()
    print("Reversed string:", reversed_string)
