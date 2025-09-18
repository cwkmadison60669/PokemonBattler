class Point():
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distanceTo(self, p2):   
        dx = self.x - p2.x
        dy = self.y = p2.y
    def __str__(self):
        print("({}, {})" .format(str(self.x), str(self.y)))


p1 = Point(0, 0)
p2 = Point(3, 4)
p1.distanceTo(p2)
print(str(p1))
