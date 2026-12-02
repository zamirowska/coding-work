
def upper_funtion(var1):
    x =''
    for letter in var1:
        if letter.isupper():
            x=x+letter +'\n'
    return(x)
word='APpLe'
word1= upper_funtion(word)
print(word1)
