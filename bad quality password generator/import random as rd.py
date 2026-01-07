import random as rd
import string

num = int(input("enter the amount of passwords you wish to generate: "))
for loop in range(num):
    chars = []
    ascii_low = string.ascii_lowercase
    for letter in ascii_low:
        chars.append(letter)
    upper_chars = []
    ascii_upp = string.ascii_uppercase
    for letter in ascii_upp:
        upper_chars.append(letter)
    symbols = []
    ascii_symbols = string.punctuation
    for letter in ascii_symbols:
        symbols.append(letter)
    lowercase = []
    uppercase = []
    punctuation = []
    counter_x = 0
    while counter_x < 5:
        x = rd.randint(0,25)
        if chars[x] in lowercase:
            continue
        else:
            lowercase.append(chars[x])
            counter_x+=1
    counter_y = 0
    while counter_y < 5:
        y = rd.randint(0,25)
        if upper_chars[y] in uppercase:
            continue 
        else:
            uppercase.append(upper_chars[y])
            counter_y+=1
    counter_z = 0
    while counter_z < 5:
        z = rd.randint(0,31)
        if symbols[z] in punctuation:
            continue
        else:
            punctuation.append(symbols[z])
            counter_z+=1
    password_list = []
    for i in range(12):
        lwcs = rd.choice(lowercase)
        upcs = rd.choice(uppercase)
        pnct = rd.choice(punctuation)
        if lwcs in password_list:
            continue
        else:
            password_list.append(lwcs)
        if upcs in password_list:
            continue
        else:
            password_list.append(upcs)
        if pnct in password_list:
            continue
        else:
            password_list.append(pnct)
    password = ""
    for i in password_list:
        password+=i
    print(f"generated password {loop+1}:{password}")
    







