import pygame
from pytmx import load_pygame

class GameMap:
    def __init__(self, path):
        self.tmx_data = None #данные о карте
        self.path = path

    def load_map(self):  # загрузка карты tmx
        try:
            self.tmx_data = load_pygame(self.path)
            print(f"map loaded: {self.tmx_data.width}x{self.tmx_data.height}")
        except Exception as error:
            print(error)

    def get_object_image(self, layer_name, obj):
        image_map ={

        }

        image_path = image_map.get(layer_name)
        img = pygame.image.load(image_path)
        img = pygame.transform.scale(img, (obj.width, obj.height))

        return img


    def draw_map(self, screen, camera):  # отрисовка карты

        tw = self.tmx_data.tilewidth  # размер тайла по ширине
        th = self.tmx_data.tileheight  # размер тайла по высоте

        start_x, end_x, start_y, end_y = camera.get_visible_range(tw, th, self.tmx_data.width, self.tmx_data.height)

        # РИСУЕМ СЛОИ ТАЙЛОВ layer
        for layer in self.tmx_data.layers:
            if not hasattr(layer, "data"):
                continue
            for y in range(start_y, end_y):
                for x in range(start_x, end_x):
                    tileID = layer.data[y][x]
                    if tileID == 0:
                        continue
                    img = self.tmx_data.get_tile_image_by_gid(tileID)
                    img.set_colorkey((0, 0, 0))

                    pos_x = x * tw - camera.camera_x
                    pos_y = y * th - camera.camera_y

                    screen.blit(img, (pos_x, pos_y))

            for obj_group in self.tmx_data.objectgroups:
                layer_name = obj_group.name
                for obj in obj_group:
                    img = self.get_object_image(layer_name, obj)
                    if img:
                        screen.blit(img, (camera.apply(obj.x, obj.y)))
                    else:
                        pygame.draw.rect(screen, (255, 215, 0),
                                         (obj.x - camera.camera_x, obj.y - camera.camera_y,
                                          obj.width, obj.height), 2)

    def get_platforms(self):
        platforms = []
        tw = self.tmx_data.tilewidth
        th = self.tmx_data.tileheight
        for layer_name in ["ground","platform"]:
            layer = self.tmx_data.get_layer_by_name(layer_name)


    def get_objects(self, id):
        objects = []
        for obj_group in self.tmx_data.objectgroups:
            if obj_group.id == id:
                for obj in obj_group:
                    objects.append({
                        "id": obj.id,
                        "x": obj.x,
                        "y": obj.y,
                        "width": obj.width,
                        "height": obj.height,
                        "layer": obj.layer,
                        "rect": pygame.Rect(obj.x, obj.y, obj.width, obj.height)
                    })
        return objects