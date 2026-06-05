Установка

1. Клонировать проект
git clone <repository-url>
2. Создать виртуальное окружение
python3 -m venv venv
source venv/bin/activate
3. Установить зависимости
pip install -r requirements.txt
4. Создать базу данных PostgreSQL
sudo -u postgres psql
CREATE DATABASE dynamic_form_db;
CREATE USER dynamic_user WITH PASSWORD '123456';
GRANT ALL PRIVILEGES ON DATABASE dynamic_form_db TO dynamic_user;
\c dynamic_form_db;
GRANT ALL ON SCHEMA public TO dynamic_user;
5. Выполнить миграции
python manage.py migrate
6. Запуск сервера
python manage.py runserver

Развертывание:

1. Установка uWSGI
pip install uwsgi

2. Конфигурация uWSGI (uwsgi.ini)
Создать файл uwsgi.ini в корне проекта:

[uwsgi]
chdir = /home/maxim/Рабочий стол/django_test
module = config.wsgi:application
home = /home/maxim/Рабочий стол/django_test/venv

master = true
processes = 2

socket = /home/maxim/Рабочий стол/django_test/uwsgi.sock
chmod-socket = 664
vacuum = true

die-on-term = true

3. Конфигурация Nginx
Создать файл:
/etc/nginx/sites-available/dynamic_form

Написать следующий код:
server {
    listen 80;
    server_name _;

    location / {
        include uwsgi_params;
        uwsgi_pass unix:/home/maxim/Рабочий стол/django_test/uwsgi.sock;
    }

    location /static/ {
        alias /home/maxim/Рабочий стол/django_test/static/;
    }
}

Активировать:
sudo ln -s /etc/nginx/sites-available/dynamic_form /etc/nginx/sites-enabled
sudo systemctl restart nginx

4. systemd сервис для uWSGI
Создать файл:
/etc/systemd/system/uwsgi.service

Содержимое файла:
[Unit]
Description=uWSGI Django Application
After=network.target

[Service]
User=maxim
WorkingDirectory=/home/maxim/Рабочий стол/django_test
ExecStart=/home/maxim/Рабочий стол/django_test/venv/bin/uwsgi --ini uwsgi.ini

[Install]
WantedBy=multi-user.target

Запуск сервиса:
sudo systemctl daemon-reload
sudo systemctl enable uwsgi
sudo systemctl start uwsgi

5. Сбор статических файлов
python manage.py collectstatic


После установки открыть:
http://<server_ip>/
