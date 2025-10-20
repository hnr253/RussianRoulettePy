import random
import time

programName = "РУССКАЯ РУЛЕТКА"
frame = "menu"
moneyPrize = random.randint(0, 88000000)
choice = ""

if frame == "menu":

    print(f"Добро пожаловать в --{programName}--")
    print("[S] чтобы начать")
    print("[X] чтобы выйти")
    choice = input()

    while frame == "menu":
        if choice == "S":
            frame = "roulette"
            choice = ""
        if choice == "X":
            print("Программа завершает свою работу...")
            time.sleep(1)
            print("Программа завершает свою работу..")
            time.sleep(1)
            print("Программа завершает свою работу.")
            time.sleep(1)
            print("Программа завершает свою работу")
            quit("!")

if frame == "roulette":
    print("")
    turn = "player"
    ammo = random.randint(1, 6)
    mag = 1
    choice = ""

    def opponent():
        global turn, frame, mag, ammo, choice
        think = random.randint(0, 5)
        action = random.randint(1, 4)
        time.sleep(think)

        if mag == 7:
            frame = "draw"
            choice = ""

        if action == 1:
            print("Оппонент наставил револьвер на свой висок. Нажав на спуск...")
            if mag != ammo:
                print(" ...ничего не произошло.")
                mag += 1
                turn = "player"
            else:
                print("БУМ!")
                frame = "win"
                choice = ""
                
        elif action == 2:

            print("Оппонент перекрутил барабан.")
            mag = 1
            ammo = random.randint(1, 6)
            turn = "player"

        elif action == 3:

            print("Оппонент наставил револьвер на вас. Нажав на спуск...")
            if mag != ammo:
                print(" ...ничего не произошло. Вы сидите в холодном поту.")
                mag += 1
                turn = "player"
            else:
                print("БУМ!")
                frame = "lose"
            
        elif action == 4:
            print("Оппонент передаёт ход вам.")
            turn = "player"

    while frame == "roulette":
        if turn == "player":
            if choice == "" and choice != "1" and "2" and "3" and "4":
                print("Ваша очередь настала! Что будете делать?")
                print("[1]: Выстрелить в себя")
                print("[2]: Крутить барабан")
                print("[3]: Выстрелить в оппонента")
                print("[4]: Пропустить ход")
                choice = input()

            if choice == "1":
                print("Щёлк...")
                time.sleep(2)
                if mag != ammo:
                    mag += 1
                    print("Ничего не произошло.")
                    choice = ""
                    turn = "opponent"
                else:
                    mag += 1
                    print("БАМ!")
                    choice = ""
                    turn = "-"
                    player_status = "dead"
                    frame = "lose"
                    break

            elif choice == "2":
                print("Вы крутите барабан револьвера...")
                time.sleep(1)
                print("Принесёт оно удачу или гибель, остаётся только гадать.")
                mag = 1
                ammo = random.randint(1, 6)
                turn = "opponent"
                choice = ""

            if choice == "3":
                print("Щёлк...")
                time.sleep(2)
                if mag != ammo:
                    mag += 1
                    print("Вам не повезло, там не было патрона.")
                    choice = ""
                    turn = "opponent"
                else:
                    print("БУМ!")
                    frame = "win"
                    break

            elif choice == "4":
                print("Вы отдаёте ход оппоненту.")
                turn = "opponent"
                choice = ""

        elif turn == "opponent":
            print("Ожидайте действия оппонента...")
            opponent()

        time.sleep(1)

if frame == "lose":

    if choice != "X":

        print("Кровь и ошмётки ваших мозгов окрасили стены. ИГРА ОКОНЧЕНА!")
        print("[X] чтобы выйти")

        choice = input()

    while frame == "lose":

        if choice == "X":
            print("Программа завершает свою работу...")
            time.sleep(1)
            print("Программа завершает свою работу..")
            time.sleep(1)
            print("Программа завершает свою работу.")
            time.sleep(1)
            print("Программа завершает свою работу")
            quit("!")

if frame == "draw":
    if choice != "X":
        print("Револьвер разряжен. НИЧЬЯ!")
        print("[X] чтобы выйти")

        choice = input()

    while frame == "lose":

        if choice == "X":
            print("Программа завершает свою работу...")
            time.sleep(1)
            print("Программа завершает свою работу..")
            time.sleep(1)
            print("Программа завершает свою работу.")
            time.sleep(1)
            print("Программа завершает свою работу")
            quit("!")

if frame == "win":

    if choice != "X":

        print("Кровь и ошмётки его мозгов окрасили стены. ВЫ ВЫИГРАЛИ!")
        if moneyPrize > 0:
            print(f"ВАШ ПРИЗ СОСТАВЛЯЕТ {moneyPrize} РУБЛЕЙ!")
        if moneyPrize == 0:
            print("ВАШ ПРИЗ СОСТАВЛЯЕТ...")
            time.sleep(0.3)
            print("...составляет...")
            time.sleep(1)
            print("НИЧЕГО!!")
        print("")
        print("[X] чтобы уйти с деньгами")
        choice = input()
    while frame == "win":
        if choice == "X":
            print("Программа завершает свою работу...")
            time.sleep(1)
            print("Программа завершает свою работу..")
            time.sleep(1)
            print("Программа завершает свою работу.")
            time.sleep(1)
            print("Программа завершает свою работу")
            quit("!")
