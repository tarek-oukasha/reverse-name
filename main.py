word = input("what word would you like to check?")
if word[::-1] == word:
    print("the word you entered is a palindrome")
else :
    print ("the word you entered is not a palindrome")