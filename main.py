from machineData import MENU
from machineData import resources
keyWords = ['espresso','latte','cappuccino','report','off']
Coins = {'quarters': 0.25,
         'dimes': 0.10,
         'nickles':0.05,
         'pennies':0.01
         }
Machine_Money = 0
Customer_money = 0
#TODO Format resources
def format_resources():
    for k in resources:
        if k == "coffee":
            print(f"{k}: {resources[k]}g")
        else:
            print(f"{k}: {resources[k]}ml")
    print(f"Money: ${Machine_Money}")

#TODO Check resources sufficient?
def check_resource(user_choose):
    for key in MENU[user_choose]["ingredients"]:
        if not resources[key] >= MENU[user_choose]["ingredients"][key]:
            print(f"Sorry😥 there is not enough {key}.")
            return False
    return True

#TODO Collect coins from customer.
def collect_coins():
    money = 0
    print("Please insert coins")
    for coin in Coins:
        while True:
            try:
                money += (int(input(f"How many {coin}: "))) * Coins[coin]
                break
            except ValueError:
                print("You typed invalid value😒, Try again.")
    return money

#TODO Check transaction successful?
def check_transaction(user_choose,customer_money):
    if customer_money >= MENU[user_choose]["cost"]:
        return True
    print(f"Sorry that's not enough money ({user_choose} Cost: ${MENU[user_choose]["cost"]}). Money refunded.")
    return False

#TODO make coffee and reduce the resources


Machine_running = True
while Machine_running:
    while True:
        user_command = input("What would you like? Choose:Espresso/Latte/Cappuccino or Report/Off: ").lower()
        if user_command in keyWords:
            break
        print("You typed invalid value😒, Try again.")

    if user_command == "off":
        Machine_running = False
        print("Coffee machine off")
    elif user_command == "report":
        format_resources()
    else:
        Machine_running = check_resource(user_command)
        if Machine_running:
            Customer_money = collect_coins()
            Machine_running = check_transaction(user_command, Customer_money)
        if Machine_running:
            for key in MENU[user_command]['ingredients']:
                resources[key] -= MENU[user_command]["ingredients"][key]
            Machine_Money += MENU[user_command]['cost']
            Customer_money -= MENU[user_command]['cost']
            if Customer_money > 0:
                print(f"Here is ${round(Customer_money,2)} in change")
            print(f"Here is your {user_command}☕️ Enjoy!")


