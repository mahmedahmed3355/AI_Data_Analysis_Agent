
import os

def save_image(image_obj, filename, folder="outputs/images"):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, filename)
    image_obj.save(path)
    return path
