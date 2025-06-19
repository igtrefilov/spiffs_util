# показать всё дерево
./spiffs_util.py 192.168.0.106 3333 tree /

# перечислить файлы в /configs
./spiffs_util.py 192.168.0.106 3333 listen /configs

# записать локальный my.bin в /binaries
./spiffs_util.py 192.168.0.106 3333 copy my.bin /binaries

# создать папку /logs
./spiffs_util.py 192.168.0.106 3333 add /logs

# удалить файл /old.bin
./spiffs_util.py 192.168.0.106 3333 del /old.bin

# Скачать /configs/settings.bin и сохранить как settings.bin
./spiffs_util.py 192.168.0.106 3333 get /configs/settings.bin

# Или положить в custom.bin
./spiffs_util.py 192.168.0.106 3333 get /configs/settings.bin -o custom.bin


