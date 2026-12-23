from items import Weapon, Potion, Armor, Amulet, Inventory

inventory = Inventory()

sword = Weapon("Меч", 3.0, 10)
potion = Potion("Зілля здоров'я", 1.0, 50)
armor = Armor("Стальні обладунки", 5.0, 15)
amulet = Amulet("Амулет сили", 0.5, 20)

inventory.add_item(sword)
inventory.add_item(potion)
inventory.add_item(armor)
inventory.add_item(amulet)

print("\nПредмети в інвентарі:")
for item in inventory.items:
    print(item)

print("\nЗілля в інвентарі:")
for potion in inventory.get_potions():
    print(potion)

print("\nБроня в інвентарі:")
for armor in inventory.get_armors():
    print(armor)