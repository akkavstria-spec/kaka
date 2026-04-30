import pandas as pd

class Level:
    def __init__(self, w, h): #w, h кол строк и столбцов массива
        self.w = w #столбцы
        self.h = h #строки
        self.tiles = [[0 for _ in range(w)] for _ in range(h)]
        # self.tiles = []
        # for y in range(h):
        #     row =[]
        #     for x in range(w):
        #         row.append(0)
        #     self.tiles.append(row)
    def set_title(self, gx, gy, tile_id):
        if 0<= gx < self.w and 0<= gy < self.h:
            self.tiles[gy][gx] = tile_id

    def save_file(self, path):
        df = pd.DataFrame(self.tiles)
        df.to_csv(path, index=False, header=False)

    def load_file(self, path):
        df = pd.read_csv(path, header= None)
        rows = df.values.tolist()

        for y in range(len(rows)):
            row = rows[y]
            for x in range(len(row)):
                self.tiles[y][x] = row[x]

