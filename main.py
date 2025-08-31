def romantoint(romaninput):

    roman = {'m':1000, 'd':500, 'c':100, 'l':50, 'x':10,'v':5, 'i': 1}

    res = 0

    for i in range(0, len(romaninput) - 1):
        if roman[romaninput[i]] < roman[romaninput[i]]:
            res += roman[romaninput[i]]
        else:
            res += roman[romaninput[i]]
    return res +roman[romaninput[-1]]

roman = input("Input roman numeral :")
    