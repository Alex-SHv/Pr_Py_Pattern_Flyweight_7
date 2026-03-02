class TreeType:
    def __init__(self, name, color, texture):
        self.name = name
        self.color = color
        self.texture = texture

    def draw(self, canvas, x, y):
        print(f"Рисую '{self.name}' (цвет: {self.color}) в координатах ({x}, {y})")

class TreeFactory:
    def __init__(self):
        self.tree_types = {}

    def get_tree_type(self, name, color, texture):
        key = (name, color, texture)
        if key not in self.tree_types:
            self.tree_types[key] = TreeType(name, color, texture)
            print(f"--- Создан новый тип дерева: {name}")
        return self.tree_types[key]

class Tree:
    def __init__(self, x, y, tree_type):
        self.x = x
        self.y = y
        self.type = tree_type

    def draw(self, canvas):
        self.type.draw(canvas, self.x, self.y)

class Forest:
    def __init__(self):
        self.trees = []
        self.factory = TreeFactory()

    def plant_tree(self, x, y, name, color, texture):
        tree_type = self.factory.get_tree_type(name, color, texture)
        tree = Tree(x, y, tree_type)
        self.trees.append(tree)

    def draw(self, canvas):
        for tree in self.trees:
            tree.draw(canvas)

forest = Forest()
forest.plant_tree(10, 10, "Дуб", "Темно-зеленый", "Грубая кора")
forest.plant_tree(15, 15, "Дуб", "Темно-зеленый", "Грубая кора")
forest.plant_tree(20, 20, "Береза", "Светло-белый", "Тонкая береста")
forest.plant_tree(30, 30, "Ель", "Хвойный", "Игольчатая")
forest.plant_tree(40, 40, "Клен", "Золотистый", "Гладкая")
forest.plant_tree(45, 45, "Клен", "Золотистый", "Гладкая")
forest.plant_tree(50, 50, "Сосна", "Темно-бурый", "Чешуйчатая")
forest.plant_tree(55, 55, "Сосна", "Темно-бурый", "Чешуйчатая")
forest.plant_tree(60, 60, "Сосна", "Темно-бурый", "Чешуйчатая")
forest.plant_tree(65, 65, "Сосна", "Темно-бурый", "Чешуйчатая")

forest.draw("Canvas_Object")

print(f"\nВсего объектов TreeType в памяти: {len(forest.factory.tree_types)}")