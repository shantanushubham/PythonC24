# Arryas - A sequnce of elements of the same type stored in contiguous memory locations.

# List
## ArrayList and LinkedList

# my_list = [10, 20, 30]  # my_list = list()
# my_list.append(1)
# my_list.append(2)
# my_list.append(3)
# print(my_list)

# print(my_list[0])
# print(my_list[1])
# print(my_list[2])

# my_list[0] = 100
# print(my_list)

# my_list.remove(100)
# print(my_list)

# my_list.insert(0, 100)
# print(my_list)

# print(my_list[-1])

# Tuple

# A tuple is like a list. But it is immutable.
# my_tuple = ()  # my_tuple = tuple()
# my_tuple = (10, 20, 30, True, "Shantanu", [-10, -20, -30])
# my_tuple2 = tuple(my_tuple)
# print(my_tuple)
# print(my_tuple2)

# my_tuple[5].append(-40)
# print(my_tuple)
# print(my_tuple2)
# my_tuple2 = (30, 40, 50)
# print(my_tuple)
# print(my_tuple2)

# Stack

# stack = [] # stack = list()
# stack.append(10)
# stack.append(20)
# stack.append(30)
# print(stack)
# stack.pop()
# print(stack)

# Queue
# queue = [] # queue = list()
# queue.append(10)
# queue.append(20)
# queue.append(30)
# print(queue)
# queue.pop(0)
# print(queue)

# Set
# A set is like a list, but it cannot contain duplicate elements. It is also unordered.

# my_set = set()  # my_set = {}
# my_set.add("Shantanu")
# my_set.add("Vipul")
# my_set.add("Vishal")
# my_set.add("Akansha")
# my_set.add("Shantanu")
# my_set.add((10,))
# my_set.add((10,))
# print(my_set)

# # Given two strings, tell me if they use the same alphabets (assuming each alphabet only appears once in each string)

# def same_alphabets(s1, s2) -> bool:
#     my_set = set()
#     for char in s1:
#         my_set.add(char)
#     for char in s2:
#         if char not in my_set:
#             return False
#     return True


# Dictionary
my_dict = {
    5: "Subham",
    6: "Akash",
    7: "Kartikeya"
} # my_dict = dict()
my_dict[1] = "Shantanu"
my_dict[2] = "Vipul"
my_dict[3] = "Vishal"
my_dict[4] = "Akansha"
print(my_dict)
my_dict[1] = "Satyam"
print(my_dict)
