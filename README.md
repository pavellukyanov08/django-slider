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

## Запуск через Docker (Рекомендуется)

Самый быстрый способ запустить проект:

1. Убедитесь, что у вас установлены **Docker** и **Docker Compose**.
2. Склонируйте репозиторий.
3. Скопируйте файл `.env.example` в `.env`:
   ```bash
   cp .env.example .env
   ```
4. Запустите проект:
   ```bash
   docker-compose up --build
   ```

Проект будет доступен по адресу: [http://localhost:8000](http://localhost:8000)
Админка: [http://localhost:8000/admin/](http://localhost:8000/admin/)
Логин: `admin` / Пароль: `admin123` (создается автоматически при первом запуске)

---

## Локальный запуск (без Docker)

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

### 3. Запуск с SQLite (для быстрой проверки)

```bash
export USE_SQLITE=1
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
