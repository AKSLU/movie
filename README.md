# Movie SQLAlchemy Example

Простой пример использования SQLAlchemy с SQLite для хранения информации о фильмах.

---

## Требования

* Python 3.10+
* Библиотека `SQLAlchemy`

Установите через pip:

```bash
pip install sqlalchemy
```

---

## Использование

1. Клонируйте репозиторий:

```bash
git clone https://github.com/AKSLU/movie.git
cd movie
```

2. Запустите скрипт:

```bash
python app.py
```

3. Скрипт создаёт базу `example.db`, добавляет два фильма и выводит их:

Пример вывода:

```
title: Movie1, data: 2021-05-05, autor: autor1
title: Movie2, data: 2020-05-05, autor: autor2
```

---

## Структура проекта

* `Movie` — модель с колонками:

  * `id` — первичный ключ
  * `title` — название фильма
  * `data` — дата выпуска
  * `autor` — автор
* Создание базы и таблицы автоматически через `Base.metadata.create_all(connect)`.
* Добавление и выборка через `session.add()` и `session.query()`.
