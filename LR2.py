import cv2
import numpy as np
import os
from datetime import datetime

folder = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(folder, "Lab2_Media")
INPUT_DIR = os.path.join(BASE, "data", "input")
OUTPUT_DIR = os.path.join(BASE, "data", "output")
LOG_FILE = os.path.join(BASE, "logs", "history.txt")

def autocontrast(img):
    return cv2.normalize(img, None, 0, 255, cv2.NORM_MINMAX)
def box_filter(img):
    return cv2.blur(img, (5, 5))

FILTER_NAME = "Автоконтраст + Box-фильтр"

def write_log(filename, status):
    time = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
    line = f"[{time}] Файл: {filename} | Фильтр: {FILTER_NAME} | Статус: {status}\n"
    with open(LOG_FILE, "a", encoding="UTF-8") as file:
        file.write(line)

def main():
    filename = input("Какой файл обработать? ").strip()
    path = os.path.join(INPUT_DIR, filename)
    try:
        with open(path, "rb") as file:
            data = file.read()
    except FileNotFoundError:
        print("Ошибка: Файл не найден")
        write_log(filename, "Файл не найден")
        return
    except PermissionError:
        print(f"Ошибка: Нет прав на чтение файла {filename}. Обратитесь к админимьратору")
        write_log(filename, "Ошибка доступа")
        return
    img = cv2.imdecode(np.frombuffer(data, dtype=np.uint8), cv2.IMREAD_COLOR)
    if img is None:
        print("Ошибка: Файл не является изображением")
        write_log(filename, "Ошибка формата")
        return
    result = box_filter(autocontrast(img))
    result_path = os.path.join(OUTPUT_DIR, "result.jpg")
    success = cv2.imwrite(result_path, result)
    if success:
        print("Изображение успешно сохранено")
        write_log(filename, "Успешно")
    else:
        print("Ошибка при сохранении изображения")
        write_log(filename, "Ошибка сохранения")

if __name__ == "__main__":
    main()
