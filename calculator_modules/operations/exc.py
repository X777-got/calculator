def get_num(x):
    while True:
        try:
            num = float(input(x))
            return num
        except ValueError:
            print("Введено не число")


        





