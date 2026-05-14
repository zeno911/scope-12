
import random

# Generates a random integer from 1 to 10 (both 1 and 10 are possible)
choosen_number = random.randint(1, 100)


attempt = 10


print('choosen number = {}'.format(choosen_number))
on = True
while on:


    user_input = int(input("guess a number"))
    if user_input == choosen_number:
        print("you are right")
        on = False
        
    else:
        attempt -= 1
        if user_input < choosen_number:
            print("number is smaller . pick a bigger number")
        else:
            print("number is biggegr . pick a smol number")
            
    print(f"wrong number, try again. life remain. {attempt}")
    if attempt == 0:
        on = False
        print('out of life')
    



    
    
    
    
    