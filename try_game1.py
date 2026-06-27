import random

# - индексы еды: 0 - название, 1 - прибавка к хп, 2 - прибавка к стамине

class Player:
    def __init__(self, name):
        self.hp = 100
        self.damage = 40
        self.stamina = 100
        self.level = 0
        self.inv = [["Оружие"], ["Броня"], ["Еда"], ["Прочее", ["money", 100]]]
        self.equipped_weapon = None
        self.equipped_armor = None
        
    def take_damage(self):
        if self.equipped_weapon is None:
            result = self.damage
        else:
            result = self.damage + self.equipped_weapon[1]
        return result

    def stamina_handler(self):
            stamina_to_punch = 1
            if self.equipped_weapon is None:
                None
            else:
                for i in range(0, 18):
                    if int(self.equipped_weapon[2]) > int(i):
                        stamina_to_punch = stamina_to_punch + 1
            return stamina_to_punch

    def attack(self, target):
        if self.hp > 0:
            if self.stamina_handler() <= self.stamina:
                target.hp -= self.take_damage()
                print(f"У монстра осталось: {target.hp} здоровья.")
            else:
                self.stamina = self.stamina + 30
                print("Игрок воздержался от удара.\n")
    
    def eat(self):
        choise = ""
        for i in self.inv[2]:
            choise = choise + f"{i}"
        print("Выберите что поесть(индекс) или выйдите(выход): ")
        print(choise)
        food = input()
        if food == "выход":
            return None
        self.hp += self.inv[2][int(food)]["stats"].get("hp", 0)
        self.stamina += self.inv[2][int(food)]["stats"].get("stamina", 0)
        print(f"Вы съели {self.inv[2][int(food)]} и восстановили {self.inv[2][int(food)]["stats"]} хп, и стамины.")
        if self.stamina > 100:
            self.stamina = 100
        if self.hp > 100:
            self.hp = 100
        self.inv[2].pop(int(food))
    
        
p = Player(input("Введите имя: "))

class Enemy:
    def __init__(self, name, hp, damage, stamina, brain): #ЗАМЕНИТЬ СТАТЫ В БУДУЩЕМ
        self.name = name
        self.hp = hp
        self.damage = damage
        self.stamina = stamina
        self.brain = brain
        self.inv = [["Оружие"], ["Броня"], ["Еда"], ["Прочее"]]
        self.equipped_weapon = None
        self.equipped_armor = None
        self.is_dodging = False
        

    def take_damage(self):
        if self.equipped_weapon is None:
            result = self.damage
        else:
            result = self.damage + self.equipped_weapon[1]
        return result

    def stamina_handler(self):
        stamina_to_punch = 10
        if self.equipped_weapon is None:
            None
        else:
            for i in range(0, 18):
                if self.equipped_weapon[2] > i:
                    stamina_to_punch = stamina_to_punch + 1
        return stamina_to_punch
                
    def dodge(self):
        self.is_dodging = True
        self.stamina = self.stamina + 30
        print("Монстер воздержался от удара.\n")

    def attack(self, target):
        if self.is_dodging == True:
            print("Монстр увернулся от удара")
        self.is_dodging = False
        if self.hp > 0:
            if self.stamina_handler() <= self.stamina:
                target.hp -= self.take_damage()
                print(f"Монстр ударил в ответ, нанеся {self.take_damage()} урона!")
            else:
                if self.brain >= 3:
                    self.dodge()
        
                


enemys = {
    "гоблин": [100, 35, 100, 1],
    "скелет": [60, 35, 90, 2],
    "снеговик": [75, 20, 150, 1]
}

def fight(p, e):
    while True:
        
        rand_enemy, value = random.choice(list(enemys.items()))

        print(rand_enemy)
        
        def level_release():
            enemy_power = 0
            level = p.level
            if level < 10:
                ememy_power = 1

        level_release()
        
        e = Enemy(rand_enemy, value[0], value[1], value[2], value[3]) #Создаем экземпляр класса и присваиваем ему статы монстра (хп, урон, стамина, мозг)
        if e:
            break
        else:
            None



    print(f"На вас напал {e.name}!\n1. есть\n2. бежать\n3. атака")
    while True:
        stek = False
        if e.hp <= 0:
            print("Вы победили монстра! награда:\n")
            if len(e.inv[0]) > 1:
                p.inv[0].append(e.inv[0][1])
                print(f"{e.inv[0][1]}\n")
            if len(e.inv[1]) > 1:
                p.inv[1].append(e.inv[1][1])
                print(f"{e.inv[1][1]}\n")
            if len(e.inv[3]) > 1:
                p.inv[3].append(e.inv[3][1])
                print(f"{e.inv[3][1]}")

            break
        elif p.hp <= 0:
            print("Вы проиграли.")
            exit()
        print(f"количество здоровья: {p.hp}\nколичество стамины: {p.stamina}\n")
        command = input(f"введите действие: ")
        if command == "есть":
            if len(p.inv[2]) > 1:
                p.eat()
            else:
                print("У вас нет еды")
                stek = True
        elif command == "бежать":
            if p.stamina < e.stamina:
                print("Вы пытались убежать, но монстр вас догнал.")
                e.stamina -= p.stamina
                p.stamina = 0
                
            else:
                print("Вы успешно убежали от монстра.")
                print("За бой вы получили: ничего.")
                break
        elif command == "атака":
            p.attack(e)
        if stek == False:
            e.attack(p)
        else:
            None

items = [
    {"name": "каменный нож", "price": 50, "type": "weapon", "stats": {"damage": 5}},
    {"name": "кожанная броня", "price": 60, "type": "armor", "stats": {"defense": 3}},
    {"name": "печенье", "price": 28, "type": "eat", "stats": {"hp": 10, "stamina": 15}},
    {"name": "арбуз", "price": 35, "type": "eat", "stats": {"hp": 15, "stamina": 10}}
]

def shop(p):
    cost_category = {
        "money": 1,
        "каменный нож": 50,
        "кожанная броня": 60,
        "печенье": 28,
        "арбуз": 35
    }

    curent_str = f"доступные для покупки вещи: "
    for i in items:
        if i in items:
            curent_str = curent_str + f"{i["name"]}-{i["price"]} "
    while True:
        command = input(f"Доступные команды:\n1. просмотреть\n2. продать\n3. купить\n4. выйти\nвведите команду: ")
        
        if command == "просмотреть":
            print(curent_str)

        elif command == "продать":
            category = input("Введите категорию вещи для продажи: ")
            if category == "оружие":
                category = 0
            elif category == "броня":
                category = 1
            elif category == "еда":
                category = 2
            elif category == "прочее":
                category = 3
            else:
                print("some error")
                return None
            print(p.inv[category])
            for i in range(1, len(p.inv[category])-1):
                if i in cost_category:
                    print(f"{i} - {cost_category[p.inv[category][i]]}")
            item = input("Введите индекс вещи для продажи: ")
            element = p.inv[category][int(item)]
            buyd = False
            

            
            for i in range(0, len(p.inv[3])):
                if "money" in p.inv[3][i]:
                    p.inv[3][i][1] += cost_category.get(element.get("name"))
                    print("значение ключа element в словаре: ", cost_category.get(element.get("name")))
                    print("успешно1")
                    p.inv[category].pop(int(item))
                    buyd = True
                    
            if buyd == False:
                p.inv[3].append(["money", cost_category.get(element.get("name"))])
                p.inv[category].pop(int(item))
                print("успешно2")
            
                
                    
                    
        elif command == "купить":
            #p.inv[3].append(["money", 1000])
            item = input("Введите название вещи для покупки: ")
            found = False

            for i in range(len(items) - 1, -1, -1):
                if items[i]["name"] == item:
                    to_inventory = items[i]
                    found = True
                    
                    balance = 0
                    for j in range(len(p.inv[3])):
                        if p.inv[3][j][0] == "money":
                            balance = p.inv[3][j][1]

                            if balance >= cost_category[item]:
                                balance = balance - cost_category[item]
                                if to_inventory["type"] == "weapon":
                                    p.inv[0].append(to_inventory)
                                    items.pop(i)
                                elif to_inventory["type"] == "armor":
                                    p.inv[1].append(to_inventory)
                                    items.pop(i)
                                elif to_inventory["type"] == "eat":
                                    p.inv[2].append(to_inventory)
                                    items.pop(i)
                                else:
                                    print("some error happend here")
                                    return None
                                p.inv[3][j][1] = balance

                                print("Покупка успешна")
                                break
                            else:
                                print("Недостаточно денег")
                                break

            if not found:
                print("вещи нет в продаже")
        elif command == "выйти":
            break
                           
        

while True:
    command = input("Доступные команды:\n1. инвентарь\n2. магазин\n3. прогулка\nВведите дейсвтие: ")
    if command == "инвентарь":
        command = input("Введите что хотите найти: оружие, броня, еда, прочее: ")
        if command == "оружие":
            print(p.inv[0])
            command = input("Введите индекс оружия, которое хотите экипировать: ")
            try:
                p.equipped_weapon = p.inv[0][int(command)]
                print(p.inv[0][int(command)], "Успешно одето")
            except IndexError:
                print("Неверный индекс ввода")
        elif command == "броня":
            print(p.inv[1])
            command = input("Введите индекс брони, которую хотите экипировать: ")
            try:
                p.equipped_armor = p.inv[1][int(command)]
                print(p.inv[1][int(command)], "Успешно одето")
            except IndexError:
                print("Неверный индекс ввода")
        elif command == "еда":
            print(p.inv[2])
            p.eat()
        elif command == "прочее":
            print(p.inv[3])
        else:
            print("Неверный ввод.")
    elif command == "магазин":
        shop(p)
    elif command == "прогулка":
        e = None
        fight(p, e)
    

    




    
    
