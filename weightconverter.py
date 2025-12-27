weight = input('Enter Your Weight: ')
selection = input('(L)bs or (K)g : ')
#bagian lbs
if selection == 'K':
    print(2.2 * int(weight))
elif selection == 'k':
    print(2.2 * int(weight))
elif selection == 'Kg':
    print(2.2 * int(weight))
#bagian kilogram
elif selection == 'L':
    print(0.45 * int(weight))
elif selection == 'l':
    print(0.45 * int(weight))
elif selection == 'lbs':
    print(0.45 * int(weight))
