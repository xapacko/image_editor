import os
from PIL import Image, ImageFilter, ImageOps
from datetime import datetime
BASE_DIR=os.path.dirname(os.path.abspath(__file__))

def main():
    filename=input("Введите имя файла для обработки (например, image1.jpg или image2.png): ")
    input_path=os.path.join(BASE_DIR,"Lab2_Media","data","input",filename) 
    output_path=os.path.join(BASE_DIR,"Lab2_Media","data","output","result.jpg")    
    log_path=os.path.join(BASE_DIR,"Lab2_Media","logs","history.txt")    
    log_message=""
    try:
        with Image.open(input_path) as img:
            print(f"Файл {filename} успешно открыт.")
            img_filtered=img.filter(ImageFilter.MedianFilter(size=3))
            
            if img_filtered.mode=="RGB":
                r,g,b=img_filtered.split()
                img_final=Image.merge("RGB", (ImageOps.equalize(r),ImageOps.equalize(g),ImageOps.equalize(b)))
            else:
                img_final=ImageOps.equalize(img_filtered)

            img_final.save(output_path,"JPEG")
            print("Обработанное изображение сохранено как result.jpg")
            log_message=(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] "f"Файл: {filename} | Фильтр: Медианный фильтр + Выравнивание гистограммы | "f"Статус: Успешно\n")

    except FileNotFoundError:
        print("Ошибка: Файл не найден")
        log_message=(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] "f"Файл: {filename} | Статус: Ошибка — Файл не найден\n")
        
    except PermissionError:
        print(f"Ошибка: Нет прав на чтение файла {filename}. Обратитесь к администратору")
        log_message=(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] "f"Файл: {filename} | Фильтр: Медианный фильтр + Выравнивание гистограммы | "f"Статус: Ошибка доступа\n")
        
    except Exception as e:
        print(f"Произошла непредвиденная ошибка: {e}")
        log_message=(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] "f"Файл: {filename} | Статус: Неизвестная ошибка — {e}\n")

    try:
        with open(log_path, "a", encoding="UTF-8") as log_file:
            log_file.write(log_message)
            
    except FileNotFoundError:
        print("Ошибка: не найдена структура Lab2_Media (logs/history.txt). "
              "Создайте папки по заданию и повторите запуск.")
        
if __name__=="__main__":
    main()
