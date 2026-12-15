# Online Python compiler (interpreter)
# Write and run Python online using this editor.
import random
import math
import time

def clear_screen():
  for i in range(200):
    print("\n")

def random_list_generation():
  n = random.randint(5,15)
  number_list = [None] * n
  number_listF = [None] * n
  available_number = [True] * n
  print("Unordered List:")
  for i in range(0, n):
    number_list[i] = random.randint(15, 75)
    print(number_list[i])
  return number_list, number_listF, available_number

def created_list_generation():
  print("How many numbers do you want in this list? >>")
  n = int(input())
  number_list = [None] * n
  number_listF = [None] * n
  available_number = [True] * n
  for i in range(n):
    print("Enter #",i+1,">>")
    number_list[i] = int(input())
  clear_screen()
  print("Unordered List:")
  for i in range(n):
    print(number_list[i])
  return number_list, number_listF, available_number

while True:
  print("Please type a number to choose an Option: (1 - Create Your Own Number List) (2 - Randomly Generate a Number List)")
  entry = int(input())
  if entry == 1:
    number_list, number_listF, available_number = created_list_generation()
    break
  elif entry == 2:
    number_list, number_listF, available_number = random_list_generation()
    break
  else:
    print("Invalid Input. Please try again.")
    time.sleep(1.5)

def list_sort(number_list, number_listF, available_number):
  
  lowest_index = 0
  n = len(number_list)
  for i in range(0,n):
    lowest_number = math.inf
    for j in range(0,n):
      if number_list[j] < lowest_number and available_number[j]:
        lowest_number = number_list[j]
        lowest_index = j
    number_listF[i] = lowest_number
    available_number[lowest_index] = False
  return number_listF 

sorted_list = list_sort(number_list, number_listF, available_number)

print("---------------------------------------\nOrdered List:")

for i in range(len(sorted_list)):
  print(sorted_list[i])



print("Also try Visualize to understand code.")