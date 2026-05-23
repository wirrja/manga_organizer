import os
import sys

if len(sys.argv) < 3:
    print("Usage: python rename_left.py <prefix> <extension>")
    sys.exit(1)

prefix = sys.argv[1]
extension = sys.argv[2]

# Получаем список файлов в текущем каталоге
files = os.listdir('.')

# Исключаем сам скрипт
script_name = os.path.basename(__file__)

for file in files:
    if file != script_name and os.path.isfile(file):
        base_name = os.path.splitext(file)[0]
        new_name = prefix + base_name + '.' + extension
        os.rename(file, new_name)
        print(f"Renamed {file} to {new_name}")