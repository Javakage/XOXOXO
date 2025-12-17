#игра Крестики-нолики
class Game:
    def __init__(self):
        self.field = [
            ['+', '1', '2', '3'],
            ['1', ' ', ' ', ' '],
            ['2', ' ', ' ', ' '],
            ['3', ' ', ' ', ' ']
        ]
        self.cross_gamer = True
        self.gamer = 'X'

    def enter_field(self):
        """рисует игровое поле"""
        for i in self.field:
            print(i)
        print("\n")

    def change_gamer(self):
        """передает очередь другому игроку"""
        if self.cross_gamer:
            self.gamer = 'X'
            self.cross_gamer = False
        else:
            self.gamer = 'O'
            self.cross_gamer = True
        print("Ходит игрок: ", self.gamer,"\n")

    def enter_char(self):
        """ввод координат для крестика|нолика"""
        while True:
            try:
                coords = input("Введите номер столбца и ряда через пробел: ").strip().split()
                print("\n")
                if len(coords) != 2:
                    print("Нужно ввести два числа через пробел!","\n")
                    continue
                x_coord=int(coords[0])
                y_coord=int(coords[1])
                
                if self.field[y_coord][x_coord] == ' ':
                    self.field[y_coord][x_coord] = self.gamer
                    break
                else:
                    print("Это место уже занято!","\n")
            except ValueError:
                print("Ошибка! Нужно ввести два числа через пробел!","\n")
            except IndexError:
                error_msg = ("Ошибка! Нужно ввести два числа через пробел "
             "или вы ввели неправильные координаты!\n")
                print(error_msg)
            except Exception as e:
                print("Ошибка: ", e,"\n")

    def check_winner(self):
        """проверка победителя"""
        for i in range(1, 4):
            # ряд
            if (self.field[i][1] == self.field[i][2] == self.field[i][3]
                    and self.field[i][1] != ' '):
                return self.field[i][1]
        for j in range(1, 4):
            # стобец
            if (self.field[1][j] == self.field[2][j] == self.field[3][j]
                    and self.field[1][j] != ' '):
                return self.field[1][j]
            
        if (self.field[1][1] == self.field[2][2] == self.field[3][3] 
                and self.field[1][1] != ' '):
            return self.field[1][1]


        if (self.field[1][3] == self.field[2][2] == self.field[3][1] 
                and self.field[1][3] != ' '):
            return self.field[1][3]
        return ' '
                

                


game = Game()
while True:
    game.enter_field()
    game.change_gamer()
    game.enter_char()
    if game.check_winner() != ' ':
        game.enter_field()
        print("Победитель - ", game.check_winner(), "\n")
        break
