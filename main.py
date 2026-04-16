from menu import Menu, MenuItem
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine
menu = Menu()
coffee_maker = CoffeeMaker()
money_machine = MoneyMachine()

is_on = True
while is_on:
    choice = input(f"What would you like to do drink?{menu.get_items()} ")
    if choice == "off":
        is_on = False
    elif choice == "report":
        coffee_maker.report()
        money_machine.report()
    else:
        p = menu.find_drink(choice)
        if p is None:
            print(f"Sorry, {choice} is not a drink.")
        elif coffee_maker.is_resource_sufficient(p):
            go = money_machine.make_payment(p.cost)
            if go:
                coffee_maker.make_coffee(p)
