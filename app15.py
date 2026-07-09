import random
items = ["korean fried chicken" , "powdered water" , "sashimi" , "coffee" ,  "decaf" , "chai-tea"]
specials = ["french onion soup" , "liquid oxygen "]
print("welcome to The 6 or 7 Guys cafe!!")
print()
def cheap_menu():
    print("WHAT would you like to order in our cheap menu??")
    print("a: korean fried chicken \nb: powdered water \nc: sashimi \nd: coffee \ne: decaf \nf:chai-tea")
    
    choice = input("Enter your choice (a-f): ").lower()
    
    if choice == 'a':
        print("You ordered Korean fried chicken! It is crispy and delicious.")
    elif choice == 'b':
        print("You ordered powdered water! Just add water to make... water.")
    elif choice == 'c':
        print("You ordered sashimi! Fresh, raw slices of fish.")
    elif choice == 'd':
        print("You ordered coffee! Time to wake up and get an energy boost.")
    elif choice == 'e':
        print("You ordered decaf! All the coffee flavor, but zero caffeine.")
    elif choice == 'f':
        print("You ordered chai-tea! A warm, spiced tea blend.")
    else:
        print("Sorry, that is not on the menu. Please choose a, b, c, d, e, or f.")

cheap_menu()
