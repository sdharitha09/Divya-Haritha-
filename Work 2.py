word = input("Enter a word: ")
count = 0
for letter in word:
    if letter.lower() in "aeiou":
        count += 1
print("Number of vowels:", count)



word = input("Enter a word: ")
if word == word[::-1]:
    print("It is a palindrome")
else:
    print("It is not a palindrome")
  

friends = []
for i in range(5):
    name = input("Enter friend name: ")
    friends.append(name.upper())
friends.sort()
print("Friends in alphabetical order:")
for name in friends:
    print(name)  friends.append(name.upper())
friends.sort()
print("Friends in alphabetical order:")
for name in friends:
    print(name)
