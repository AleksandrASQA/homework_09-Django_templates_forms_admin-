# Домашнее задание №9 — Django ORM, Шаблоны, Формы, Админка

Сквозной кейс курса **«Путь Степана: от прототипа к проекту»** 

Проект интернет-магазина, развивающийся от моделей и ORM до полноценного веб-интерфейса с формами, валидацией и кастомизированной админкой.

---

## 📦 Технологии

- **Python** 3.12
- **Django** 6.1.4
- **SQLite** (для разработки)
- **VS Code** + Git

---

## 🚀 Быстрый старт

```bash
# 1. Клонировать репозиторий
git clone https://github.com/AleksandrASQA/homework_09-Django_templates_forms_admin-.git
cd homework_09-Django_templates_forms_admin-

# 2. Создать виртуальное окружение
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 3. Установить зависимости
pip install django

# 4. Применить миграции
python manage.py migrate

# 5. Наполнить БД тестовыми данными
python manage.py seed_store

# 6. Создать суперпользователя
python manage.py createsuperuser

# 7. Запустить сервер
python manage.py runserver
```
Сайт: http://127.0.0.1:8000/

Админка: http://127.0.0.1:8000/admin/


🗂 Структура проекта
```bash
Homework_9/
├── ecommerce_project/          # настройки проекта
│   ├── settings.py
│   └── urls.py
├── store/                      # приложение магазина
│   ├── models.py               # Category, Product, Tag
│   ├── admin.py                # регистрация + кастомные действия
│   ├── forms.py                # ProductForm с валидацией
│   ├── views.py                # контроллеры (список, детали, CRUD)
│   ├── urls.py                 # маршруты приложения
│   ├── migrations/             # файлы миграций
│   ├── templates/store/        # HTML-шаблоны
│   │   ├── base.html
│   │   ├── product_list.html
│   │   ├── product_detail.html
│   │   └── product_form.html
│   └── management/commands/
│       └── seed_store.py       # кастомная команда наполнения БД
├── docs/                       # скриншоты для отчёта
├── seed_data.py                # альтернативный скрипт наполнения
├── .gitignore
├── manage.py
└── README.md
```

Шаблоны (Использованы block и extends для наследования):
```bash
store/templates/store/
├── base.html              # Базовый шаблон с навигацией
├── product_list.html      # Список товаров
├── product_detail.html    # Детали товара
└── product_form.html      # Форма добавления/редактирования
```

Формы и валидация (store/forms.py):
```bash
a) Цена не может быть отрицательной — clean_price()
b) Название не должно быть пустым — clean_name()
c) Ошибки отображаются в шаблоне product_form.html
```

Кастомные действия в админке (@admin.action):
```bash
✅ Опубликовать выбранные товары
✅ Снять с публикации
✅ Увеличить цену на 10% (с использованием F-выражения)
```

Кастомные команды:
```bash
# Наполнить БД тестовыми данными (идемпотентно, через get_or_create)
python manage.py seed_store

# Альтернативный способ через cmd
python manage.py shell < seed_data.py
```

URLs
```bash
/                         product_list     Список опубликованных товаров
/product/<int:pk>/        product_detail   Детали товара
/product/create/          product_create   Форма добавления товара
/product/<int:pk>/edit/   product_edit     Форма редактирования товара
/admin/                   -                Админ-панель Django
```
