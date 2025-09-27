# example_7.py
from PIL import Image, ImageDraw


class Shape:
    def __init__(self):
        # Колір тла
        self.back_color = (155, 213, 117, 100)
        # Створюємо зображення 500 * 500
        self.im = Image.new('RGBA', (500, 500), self.back_color)
        self.draw1 = ImageDraw.Draw(self.im)

    def draw(self):
        pass

    def erase(self):
        self.im = Image.new('RGBA', (500, 500), self.back_color)
        self.draw1 = ImageDraw.Draw(self.im)

    def save(self):
        print("Background was created")
        return self.im.save('picture.png', quality=95)


class Circle(Shape):
    def draw(self):
        self.draw1.ellipse((75, 100, 175, 200), fill='yellow', outline=(255, 255, 255))

    def erase(self):
        self.draw1.ellipse((75, 100, 175, 200), fill=self.back_color)

    def save(self):
        print("Image with circle was created")
        return self.im.save('draw-circle.png', quality=95)


class Square(Shape):
    def draw(self):
        self.draw1.rectangle((200, 100, 300, 200), fill='blue', outline=(255, 255, 255))

    def erase(self):
        self.draw1.rectangle((200, 200, 300, 200), fill=self.back_color)

    def save(self):
        print("Image with square was created")
        return self.im.save('draw-square.png', quality=95)


class Triangle(Shape):
    def draw(self):
        self.draw1.polygon([(400, 100), (350, 200), (450, 200)], fill=(255, 255, 255))

    def erase(self):
        self.draw1.polygon([(400, 100), (350, 200), (450, 200)], fill=self.back_color)

    def save(self):
        print("Image with triangle was created")
        return self.im.save('draw-triangle.png', quality=95)


class Cone(Shape):
    def draw(self):
        self.draw1.polygon([(250, 100), (200, 250), (300, 250)], fill = 'orange', outline = (255, 255, 255))
        self.draw1.ellipse((200, 240, 300, 260), fill='brown', outline = (255, 255, 255))

    def erase(self):
        self.draw1.polygon([(250, 100), (200, 250), (300, 250)], fill=self.back_color)
        self.draw1.ellipse((200, 240, 300, 260), fill=self.back_color)

    def save(self):
        print("Image with cone was created")
        return self.im.save('draw-cone.png', quality=95)


class Paraboloid(Shape):
    def draw(self):

        start_x, start_y = 250, 450
        max_radius = 190
        height = 280

        koff = height / (max_radius ** 2)

        start_color = (19, 6, 46)
        end_color = (203, 184, 242)

        for i in range(height+1):
            k_height = i / (height)

            rad_x = int(((k_height * height) / koff) ** 0.5)
            y = int(start_y - k_height * height)
            rad_y = int(rad_x * 0.4)

            outline = tuple( int(start_color[j] + (end_color[j] - start_color[j]) * k_height) for j in range(3))

            self.draw1.ellipse((start_x - rad_x, y - rad_y, start_x + rad_x, y + rad_y), outline=outline)


    def erase(self):
        super().erase()

    def save(self):
        print("Image with paraboloid was created")
        return self.im.save('draw-paraboloid.png', quality=95)


def work_with_obj(obj):
    obj.draw()
    obj.save()


def update_obj(obj):
    obj.erase()
    obj.save()


def menu():
    while True:
        value = int(input('\nМЕНЮ:\n\t1. Cтворити тло\n\t2. Cтворити коло\n\t3. Cтворити квадрат\n\t4. Cтворити трикутник'
                          '\n\t5. Створити конус\n\t6. Створити парабалоід'
                          '\n\t7. Зафарбувати коло\n\t8. Зафарбувати квадрат\n\t9. Зафарбувати трикутник\n\t'
                          '10. Зафарбувати конус\n\t11. Зафарбувати парабалоід\n\t'
                          '12. Вихід з програми\nОберіть необхідний пункт меню: '))
        match value:
            case 1:
                s = Shape()
                s.save()
            case 2:
                c = Circle()
                work_with_obj(c)
            case 3:
                sq = Square()
                work_with_obj(sq)
            case 4:
                t = Triangle()
                work_with_obj(t)
            case 5:
                cn = Cone()
                work_with_obj(cn)
            case 6:
                p = Paraboloid()
                work_with_obj(p)
            case 7:
                c = Circle()
                update_obj(c)
            case 8:
                sq = Square()
                update_obj(sq)
            case 9:
                t = Triangle()
                update_obj(t)
            case 10:
                cn = Cone()
                update_obj(cn)
            case 11:
                p = Paraboloid()
                update_obj(p)
            case 12:
                break
            case _:
                print('Оберіть пункт меню корректно!!!')


if __name__ == '__main__':
    menu()
