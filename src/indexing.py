#exercise 5.1
#Read the first element of a sequence.
#a=[1,2,3,4,5,6,6,6]
#print(a[0])
#Read the element at index 2 .
#print(a[2])
#Read the last element using a negative index.
#print(a[-1])
#Read the second-to-last element.
#print(a[-2])
#Express the index of the last element using the length of the sequence.
#index_last_element=len(a)
#Check what happens when the index is equal to the length.
#print(a[index_last_element]), will be out of range since the counting system starts at 0 a=o you would have to do len-1
#Use a variable as an index.
#user_index=int(input("Enter a number between 0 and 7: "))
#print(a[user_index])
#Index a string and a tuple. string[index], tuple[index]

#exercise 5.2
colors = ["red", "green", "blue", "yellow"]
word = "Python"
point = (3, 5)
numbers = [10, 20, 30, 40, 50]
#print(colors[0])= red
#print(colors[2])= blue
#print(colors[-1])= yellow
#print(colors[-3])= green
#print(word[0])= P
#print(word[-1])= n
#print(word[4])= o
#print(point[1])= 5
#print(numbers[2])= 30
i=3
print(numbers[i])
print(numbers[i + 1])
#print(numbers[5]) gives IndexError: list index out of range
#Why does Python start counting at 0 ? It represents the distance between the start of a sequence and the null term.
#What is the last valid index for a sequence with n elements? n-1
#What is the name of the error caused by an index that is too large? IndexError
#What is the difference between colors[1] and colors[-1] ? one starts counting from the begging of the list whilst the other counts from the end
#Can you use an expression such as i + 1 as an index? Yes you are able to use i+1 as an index.
#Does indexing work the same way for strings and tuples? Works the exact same.

