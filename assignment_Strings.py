# Taking first name and last name as input
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")

# Combining first name and last name

full_name = first_name + " " + last_name

# Printing full name in title case
print("Full Name:", full_name.title())

#CHARACTER COUNT 

sentence = input("Enter a sentence: ")
total_length = len(sentence)
length_without_spaces = len(sentence.replace(" ", ""))
print("total-length:" , total_length)
print("length-withomaut-spaces:" , length_without_spaces)

#SLICING PRACTICE
text="Saylani mass IT Training"
print("first 7 characters:" , text[:7])
print("last 8 charaters :" , text[-8:])
print("reversed string:" , text[::-1])

#VOWEL COUNTER
word=input("enter a word :")
count=0
for char in word :
    if char.lower() in 'aeiou':
        count += 1
print("Number of vowels in the word:", count)

#PALINDROME CHECK
word = input("Enter a word to check if it's a palindrome: ")
cleaned_word = word.replace(" ", "").lower()
print("cleaned word:", cleaned_word)
if cleaned_word == cleaned_word[::-1]:
    print(f"{word} is a palindrome.")
    
    #WORDS COUNTER
    sentence = input("Enter a sentence to count words: ")
    words = sentence.split()
    total_words = len(words)
    word_count = len(words)
    longest_word = max(words, key=len)
    print("Number of words in the sentence:", word_count)
    print("Longest word in the sentence:", longest_word)
    print("Total words:", total_words)
    
   # REPLACE AND CLEEAN
   
text ="i love programming in c++"
text = text.strip()
text = text.replace("c++", "python")
print("Updated text:", text)
    
    #EMAIL USERNAME
email = input("Enter your email address: ")
position = email.index("@")
username = email[:position]
print("Username extracted from email:", username) 

 #PASSWORD STRENGTH 
        
password = input("Enter your password: ")

# Initializing variables
has_upper = False
has_lower = False
has_digit = False

# Checking each character
for char in password:
    if char.isupper():
        has_upper = True
    elif char.islower():
        has_lower = True
    elif char.isdigit():
        has_digit = True

# Checking password length
if len(password) < 8:
    print("Weak: Password must be at least 8 characters long.")

if not has_upper:
    print("Weak: Password must contain at least one uppercase letter.")

if not has_lower:
    print("Weak: Password must contain at least one lowercase letter.")

if not has_digit:
    print("Weak: Password must contain at least one digit.")


if len(password) >= 8 and has_upper and has_lower and has_digit:
    print("Strong Password!")
else:
    print("Weak Password!")

   # CHARATER FREQUENCY
word = input("Enter a word: ")
for char in word:
    if word.index(char) == word.find(char):
        print(char, "appears", word.count(char), "times")

    