# вывести справку о доступных командах
python3 spiffs_util.py -h

# показать всё дерево
python3 spiffs_util.py 192.168.0.106 3333 tree /spiffs

# перечислить файлы в /configs
python3 spiffs_util.py 192.168.0.106 3333 listen /configs

# записать локальный my.bin в /binaries
python3 spiffs_util.py 192.168.0.106 3333 copy my.bin /binaries

# создать папку /logs
python3 spiffs_util.py 192.168.0.106 3333 add /logs

# удалить файл /old.bin
python3 spiffs_util.py 192.168.0.106 3333 del /old.bin

# Скачать /configs/settings.bin и сохранить как settings.bin
python3 spiffs_util.py 192.168.0.106 3333 get /configs/settings.bin

# Или положить в custom.bin
python3 spiffs_util.py 192.168.0.106 3333 get /configs/settings.bin -o custom.bin

# Отформатировать доступную flash память
python3 spiffs_util.py 192.168.0.106 3333 format

# Скопировать папку src и все вложенные подпапки и файлы на flash память в директорию /spiffs/
python3 spiffs_util.py 192.168.0.106 3333 copydir ~/esp/ESP32/web/src/. /spiffs/src

# Удалить папку src и все вложенные подпапки и файлы с flash памяти в директории /spiffs/
python3 spiffs_util.py 192.168.0.106 3333 rmdir /spiffs/src
