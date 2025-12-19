class Point:
    def __init__(self, num, x, y):
        self.x = x
        self.y = y
        self.number = num

    def __str__(self):
        return f'{self.number} {self.x} {self.y}\n'


class PointList:
    def __init__(self, path, pref):
        self.point_list = []
        self.file_path = path
        self._import(pref)

    def _import(self, pref):
        i = 1
        with (open(self.file_path, "r") as file):
            for line in file:
                line = line.strip().replace("Punkt: X=","").replace("Y=","").replace("Z=","")
                point = line.split("  ")
                self.point_list.append(str(Point(pref+str(i), point[1], point[0])))
                i += 1

    def export_points(self):
        with open(self.file_path.replace(".txt", "_wynik.txt"), "w") as w_file:
            w_file.writelines(self.point_list)


path = input("Podaj ścieżkę do pliku: ")
pref = input("Podaj prefix: ")

a = PointList(path, pref)
a.export_points()


