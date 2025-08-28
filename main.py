MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee":100,
}
COIN_VALUES = {"quarter": 0.25, "dimes": 0.10, "nickel": 0.05, "pennies": 0.01}

def dollar_convertor(money):
    result = 0
    for key in money:
        result += (COIN_VALUES[key] * money[key])
    return result

def is_ingredient_enough(coffee_type):
    coffee_ingredients = MENU[coffee_type]["ingredients"]
    for key in coffee_ingredients:
        if key in resources:
            if resources[key] < coffee_ingredients[key]:
               print(f"We don't have enough {key} , Current available {key} : {resources[key]}")
               return False
            else:
                resources[key] -= coffee_ingredients[key]
        else:
            print(f"Ingredient {key} not available")
            return False
    print(f"Your {user_demand} is ready , Enjoy ☕")
    return True

def is_money_enough(money_dict):
    require_money = MENU[user_demand]["cost"]
    converted_money = dollar_convertor(money_dict)
    if converted_money < require_money:
        print(f"You don't have enough money for {user_demand} , Cost for {user_demand} is ${require_money} ")
        return False
    else:
        resources["money"] = round(resources.get("money", 0) + require_money, 2)
        if converted_money > require_money:
           refund = round(converted_money - require_money, 2)
           print(f"💰 You overpaid. Refunding ${refund}...")
           return True
    return False

should_continue = True
while should_continue:
   user_demand=input("What would you like? (espresso/latte/cappuccino):").strip().lower()
   if user_demand == "report":
     print(f"milk :{resources['milk']}ml")
     print(f"water :{resources['water']}ml")
     print(f"coffee:{resources['coffee']}gms")
     print(f"money: ${resources.get('money', 0)}")
   elif user_demand not in ["espresso" ,"latte" , "cappuccino"]:
     print("We only serve espresso, latte, cappuccino")
   elif user_demand == "off":
       should_continue= False
   else:
     quarter = int(input("how many quarter"))
     dimes = int(input("how many dimes "))
     nickel = int(input("how many nickel"))
     pennies = int(input("how many pennies"))

     money_dict = {"quarter": quarter, "dimes": dimes, "nickel": nickel, "pennies": pennies}
     money_enough =  is_money_enough(money_dict)
     if money_enough:
         ingredients_enough = is_ingredient_enough(user_demand)
         if not ingredients_enough:
             print("Your full refund is in progress")
             resources["money"] -= MENU[user_demand]["cost"]

     should_rerun = input("Do you want to have something else type y or n").strip().lower()

     if should_rerun == "y":
        should_continue = True
     else:
       should_continue = False


