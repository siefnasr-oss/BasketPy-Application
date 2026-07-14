
#=================================== BasketPy App ===============================================

products = {
    "Milk": {
        "price":25.5,
        "quantity":40
    },
    "Bread": {
        "price":12.0,
        "quantity":60
    },
    "Eggs": {
        "price":45.0,
        "quantity":30
    },
    "Rice": {
        "price":60.0,
        "quantity":100
    },
    "Sugar": {
        "price":35.0,
        "quantity":80
    },
    "Cooking Oil": {
        "price":90.0,
        "quantity":25
    },
    "Chicken": {
        "price":110.0,
        "quantity":15
    },
    "Tomatoes": {
        "price": 15.0,
        "quantity":50 
    },
    "Cheese": {
        "price":75.0,
        "quantity":20
    },
    "Juice": {
        "price":20.0,
        "quantity":45
    }
}


# Users With An Account 

MembersInfo = {
    "Ahmed" : "ahmed@123",
    "Mohamed" : "mo121314",
    "Aya" : "aya000@1",
    "Ibrahim" : "hema515",
    "Yusef" : "joo90913",
    "Alaa" : "alaa1562004",
    "Nada" : "nada_2004",
    "Bassem" : "bassem4545"
}


# Variables Definition

condition1 = True
condition2 = True
condition3 = True
condition4 = True
condition5 = True
total_price = 0

# Cart 

cart = {}

# Login

print(" HELLO IN 'BASKETBY' APP ".center(31,'*'))
print('\n')

username = input ("Enter Your User Name Please : ").strip().capitalize()

while condition3 :

    if username in MembersInfo.keys() : # if,else : Name condition

        print(f"Hello {username}\n")

        userpassword = input ("Enter Your Password Please: ").strip().lower()

        if userpassword == MembersInfo[username] : # if,else Password Condition

            print(f"Hello {username}, Welcome Back What Do You Have Today?\n")

            for product in products : # for Loop ,Print Products

                print(f"# {product}")

                for detal_key , detal_value in products[product].items() :

                    print(f"- {detal_key}: {detal_value}")

            while condition4 :

                print("\n")
                quation1 = input("Do You Want To Place An Order? (Y/N): ").strip().capitalize()

                if quation1 == 'Yes' or quation1 == 'Y' : # if,elif,else , Quation 1 Answer
            
                    while condition1 : 

                        order1 = input ("Choose Product: ").strip().title()

                        if order1 in products.keys() : # if,else, Product In Or Not

                            while condition5 :

                                order2 = int(input ("Enter Quantity: "))

                                if order2 > 0 and order2 <= products[order1]["quantity"] : # if,else, Quantity In Or Not
                
                                    cart[order1] = order2
                    
                                    print(f"Ok {username}, Now Your Order Is: {cart}")

                                    break

                                else :

                                    print("We Don't Have This Quantity, Check Products List Please!")

                                    continue
                        
                        else :

                            print("We Don't Have This Product, Check Products List Please! ")

                            continue



                        quation2 = input("Would You Like To Place Another Order (Y/N)? ").strip().capitalize()

                        if quation2 == 'Yes' or quation2 == 'Y' : # if,elif,else, Quation 2 Answer
                                    
                            condition1 = True

                        elif quation2 == 'No' or quation2 == 'N' :

                            condition1 = False
                            condition4 = False
                            condition3 = False
                                
                        else :

                            print("Wrong Choose, Try Again!")

                            continue

                elif quation1 == 'No' or quation1 == 'N' :

                    print(f"Thank U 4 Your Time! {username}")

                    condition3 = False

                    break
                    

                else :
                
                    print("Wrong Choice, Try Again")

                
            else :
                
                print("\n")

                print("Thanks 4 Ur Order!\n")

                for prod_key, prod_value in cart.items() : # for loop , print user products

                    print(f"# Product: *{prod_key} , # Quantity: *{prod_value} , # Price: *{products[prod_key]['price'] * prod_value}")

                    total_price += (products[prod_key]["price"] * prod_value)

                print(f" Total = {total_price:,} EGP ".center(32,'*'))

                
                


        else :

            print("Wrong Password, Try Again!")

            continue                

    else :

        newmember = input("You Don't Have An Account, Would You Like To Create One? (Y/N)? ").strip().capitalize()

        if newmember == 'Yes' or newmember == 'Y' :

            newname = input("Type Your First Name: ").strip().capitalize()

            newpassword = input("Type A Password: ").strip().lower()

            MembersInfo.update({newname : newpassword})

            print(f"Ok {newname}, Now You Have An Acount In Our App!")

            continue
        
        elif newmember == 'No' or newmember == 'N' :
            
            print("Thank U 4 Your Time!")

            break

        else :

            print("Wrong Choice, Try Again Please")

                        



            
