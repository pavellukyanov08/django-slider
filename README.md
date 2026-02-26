# Django Slider Project

Тестовое задание: страница со слайдером на Django 5.2, Bootstrap 5, Slick Slider, django-filer, django-admin-sortable2.

---

## Стек

| Технология | Версия |
|---|---|
| Python | 3.12 |
| Django | 5.2 |
| MySQL | 8+ |
| Bootstrap | 5.3 |
| Slick Slider | 1.8.1 |
| django-filer | 3.4.4 |
| django-admin-sortable2 | 2.3.1 |
| easy-thumbnails | 2.10.1 |

---

## Установка и запуск

### 1. Клонировать репозиторий

```bash
git clone <url-link>
cd django-slider-task
```

### 2. Создать виртуальное окружение и установить зависимости

```bash
cd django_project
python3 -m venv venv
source venv/bin/activate

pip install -r ../req.pip
```

### 3. Запуск с MySQL (production)

Создать базу данных и пользователя:

Задать переменные окружения (или `.env`):

```bash
export DB_NAME=slider_db
export DB_USER=slider_user
export DB_PASSWORD=slider_pass
export DB_HOST=127.0.0.1
export DB_PORT=3306

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

---

## Возможности

### Слайдер
- **Slick Slider Syncing** — большой слайдер + навигация миниатюрами (синхронизированы)
- **Fullscreen галерея** — клик по большой фотографии открывает Lightbox2 с возможностью листать все слайды

### Админка Django
- Загрузка изображений через **django-filer** (Media Library)
- **Превью** картинки прямо в списке записей
- **Drag & drop** сортировка слайдов через **django-admin-sortable2**
- Все подписи на **русском языке**
- Управление порядком, названием и фотографией каждого слайда
