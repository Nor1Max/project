# Meridian API

REST API для барбершопа: продукты, корзина, заказы, курьеры, пункты выдачи.

## Стек

- Python 3.14+
- FastAPI + SQLAlchemy 2.0 (async)
- PostgreSQL (psycopg3)
- Alembic
- Pydantic v2
- AuthX (JWT в cookies)

## Требования

- Python 3.14+
- PostgreSQL 14+ (или OpenServer)
- Git

---

## Установка

### 1. Клонировать проект

```bash
git clone <url>
cd backend
```

### 2. Создать виртуальное окружение

```bash
python -m venv venv
```

Активировать:

- **Windows:** `venv\Scripts\activate`
- **Linux/macOS:** `source venv/bin/activate`

### 3. Установить зависимости

```bash
python -m pip install -r requirements.txt
```

### 4. Создать базу данных

**Вариант A. Через psql:**

```sql
CREATE DATABASE meridian;
```

**Вариант B. Через OpenServer:**

- Открой **Настройки** → **Сервер** → **PostgreSQL** — узнать порт, логин, пароль.
- **Дополнительно** → **PostgreSQL** — открыть консоль.
- Выполнить: `CREATE DATABASE meridian;`

### 5. Настроить `.env`

Создай файл `.env` в корне проекта:

```
DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/meridian
JWT_SECRET_KEY=your-super-secret-key-min-32-chars
JWT_ACCESS_COOKIE_NAME=my_access_cookie
JWT_REFRESH_COOKIE_NAME=my_refresh_cookie
```

**Расшифровка `DATABASE_URL`:**

```
postgresql+psycopg://ПОЛЬЗОВАТЕЛЬ:ПАРОЛЬ@ХОСТ:ПОРТ/ИМЯ_БД
```

- **ПОЛЬЗОВАТЕЛЬ** — обычно `postgres`
- **ПАРОЛЬ** — пароль из OpenServer/PostgreSQL (если пустой — оставь пусто: `postgres:@localhost`)
- **ХОСТ** — `localhost` или `127.0.0.1`
- **ПОРТ** — `5432` (по умолчанию)
- **ИМЯ_БД** — `meridian`

**JWT_SECRET_KEY** — сгенерировать:

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Скопируй результат в `.env`.

### 6. Применить миграции

```bash
python -m alembic upgrade head
```

### 7. Запустить сервер

```bash
python -m uvicorn main:app --reload
```

- **API:** http://127.0.0.1:8000
- **Swagger:** http://127.0.0.1:8000/docs

---


## Основные эндпоинты

### Auth
- `POST /auth/register` — регистрация
- `POST /auth/login` — вход (ставит cookies)
- `POST /auth/refresh` — обновить access-токен
- `POST /auth/logout` — выход

### User
- `GET /user/me` — профиль
- `PATCH /user/me` — обновить
- `DELETE /user/me` — удалить аккаунт

### Product / Cart / Order
- `GET /product/all` — продукты
- `GET /cart/user_cart` — своя корзина
- `POST /order/checkout/pickup` — оформить самовывоз
- `POST /order/checkout/courier` — оформить доставку
- `GET /order/my` — мои заказы

### Admin (`/admin/*`)
Только для `is_admin=true`:

- `GET /admin/user/all` — все пользователи
- `GET /admin/order/all` — все заказы
- `PATCH /admin/order/{id}/status` — сменить статус
- `PATCH /admin/order/{id}/assign-courier` — назначить курьера

**Полная документация:** http://127.0.0.1:8000/docs

---

## Полезные команды

```bash
# Запуск сервера
python -m uvicorn main:app --reload

# Создать миграцию
python -m alembic revision --autogenerate -m "описание"

# Применить миграции
python -m alembic upgrade head

# Откатить одну миграцию
python -m alembic downgrade -1

# Показать текущую ревизию
python -m alembic current
```

---
