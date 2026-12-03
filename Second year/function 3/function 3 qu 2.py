def upper_function(word, opt):
    k =''
    if opt == 1:
        for letter in word:
            if letter.isupper(): # islower()  # isdigit()
                k = k +letter
    elif opt == 2:
        for letter in word:
            if letter.islower():
                k = k +letter
    else :
        for letter in word:
            if letter.isdigit():
                k = k +letter
    return k

word=input('enter a word and a number')
answer = upper_function(word, 1)
print(answer)