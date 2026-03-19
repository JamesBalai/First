
def hello():
    print("Hello, World!")
hello()

def return_hello():
    return "Hello, World!"
print(return_hello())

def add_numbers(a, b):
    return a + b
print(add_numbers(5, 3))

list_of_numbers = [5, 2, 9, 1, 5, 6]

def sort_numbers(numbers):
    sorted_numbers = numbers.copy()  # Create a copy of the original list
    sorted_numbers.sort()  # Sort the copied list
    return sorted_numbers

print(sort_numbers(list_of_numbers))  # Prints the sorted list


def sort_numbrers_2(*args):
    new_list = list(args)  # Convert the Tuple to a List
    new_list.sort()
    return new_list

print(sort_numbrers_2(5, 2, 9, 1, 5, 6))  # Prints the sorted list

class rugby_player:
    def __init__(self, name, position):
        self.name = name
        self.position = position

    def display_info(self):
        return f"{self.name} plays as a {self.position}"
    
player1 = rugby_player("John Doe", "Fly-half")
print(player1.display_info())

print(player1.name)

class rugby_coach(rugby_player): # Inherit from rugby_player
    def __init__(self, name, position, team):
        super().__init__(name, position)  # Call the parent class constructor
        self.team = team

    def display_coach_info(self):
        return f"{self.name} is the coach of {self.team} and used to play as a {self.position}"
    
coach1 = rugby_coach("Jane Smith", "Scrum-half", "Warriors")
print(coach1.display_coach_info())

# Tuple is an immutable data structure, meaning that once it is created, its contents cannot be changed.
my_tuple = (1, 2, 3, 4, 5)
print(my_tuple[0])  # Accessing the first element of the tuple
print(my_tuple[1:4])  # Slicing the tuple to get a subset of elements
print(my_tuple[-1]) # Accessing the last element of the tuple

# Dictionaries are mutable data structures that store key-value pairs. They allow for fast lookups and are useful for representing structured data.
my_dict = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}
print(my_dict["name"])  # Accessing the value associated with the key "name"
print(my_dict.get("age"))  # Accessing the value associated with the key "age" using the get method
print(my_dict.keys())  # Getting all the keys in the dictionary
print(my_dict.values())  # Getting all the values in the dictionary
print(my_dict.items())  # Getting all the key-value pairs in the dictionary
my_dict["country"] = "USA"  # Adding a new key-value pair to the dictionary
print(my_dict)
my_dict["age"] = 31  # Updating the value associated with the key "age"
print(my_dict)
my_dict.pop("city")  # Removing the key-value pair with the key "city"
print(my_dict)

for key,value in my_dict.items():  # Iterating through the dictionary and printing each key-value pair
    print(f"{key}: {value}")

for key in my_dict.keys():  # Iterating through the dictionary and printing each key
    print(f"Key: {key}")

for value in my_dict.values():  # Iterating through the dictionary and printing each value
    print(f"Value: {value}")

my_dict.clear()  # Removing all key-value pairs from the dictionary
print(my_dict)

# Dictionaries can also be nested, meaning that a dictionary can contain another dictionary as a value. This allows for more complex data structures and is useful for representing hierarchical data.
nested_dict = {
    "person1": {
        "name": "Alice",
        "age": 30,
        "city": "New York"
    },
    "person2": {
        "name": "Bob",
        "age": 25,
        "city": "Los Angeles"
    }
}
print(nested_dict["person1"]["name"])  # Accessing the name of person1
print(nested_dict["person2"]["age"])  # Accessing the age of person2
nested_dict["person1"]["country"] = "USA"  # Adding a new key-value pair to person1's dictionary
print(nested_dict)
for person, info in nested_dict.items():  # Iterating through the nested dictionary and printing each person's information
    for key, value in info.items():
        print(f"{person} - {key}: {value}")

