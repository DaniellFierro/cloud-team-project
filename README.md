# Cloud Service Catalog

Учебное HTTP-приложение для знакомства с моделями **IaaS**, **PaaS** и **SaaS**.
Каталог доступен как JSON API; главная HTML-страница содержит ссылки на API и проверку состояния.

## Автор

Сазонов Даниил Евгеньевич, группа ДОТ2026_ИСР262дк, GitHub **DaniellFierro**.
Работа выполняется индивидуально: разработка, документация и самопроверка.

## Возможности

- Просмотр каталога трёх моделей облачных сервисов.
- Проверка работы HTTP-процесса через `/health`.
- Настройка заголовка, интерфейса и порта через окружение.
- Семь автоматических тестов реального HTTP-сервера.

## Архитектура

Простой монолит: один процесс Python и локальный JSON-файл. Клиент отправляет GET,
обработчик выбирает маршрут и формирует HTML или JSON. При запросе каталога обработчик
читает `app/services.json`. Записи через API нет; обновление каталога выполняется через Git.

| Компонент | Назначение | Взаимодействие |
|---|---|---|
| Браузер / curl | Клиент | HTTP GET к серверу |
| `app/main.py` | Маршрутизация и ответы | Читает каталог и переменные окружения |
| `app/services.json` | Данные каталога | JSON с массивом `services` |
| Окружение процесса | Настройка запуска | `HOST`, `PORT`, `APP_TITLE` |

```text
Клиент → HTTP-сервер → services.json
Клиент ← HTML / JSON ← HTTP-сервер
```

Подробнее: [архитектура](docs/architecture.md), [формат каталога](docs/services.md).

## Структура репозитория

```text
app/                 исходный код и services.json
config/example.env   безопасный пример окружения
docs/                техническая документация
tests/test_app.py    HTTP-тесты
.github/             шаблоны Issues и Pull Requests
.gitignore           исключения Git
requirements.txt     зависимость Flask
README.md            входная точка документации
```

## Технологии и зависимости

Python 3.12, Flask, Git и GitHub.
Для Linux требуются пакеты `python3`, `python3-venv`, `python3-pip`, `git`, `curl`.
Flask устанавливается из `requirements.txt`. Ruff и pytest перечислены отдельно в `requirements-dev.txt`.

## Запуск в Linux

1. Клонировать репозиторий и создать отдельное окружение.

```bash
git clone https://github.com/DaniellFierro/cloud-team-project.git
cd cloud-team-project
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
```

2. Задать параметры и запустить приложение.

```bash
export APP_TITLE="Cloud Service Catalog"
export HOST=127.0.0.1
export PORT=5000
python -m app.main
```

3. Во втором терминале проверить ответы.

```bash
curl -i http://127.0.0.1:5000/
curl -i http://127.0.0.1:5000/health
curl -i http://127.0.0.1:5000/api/services
```

Для остановки нажмите Ctrl+C в терминале сервера.

## Запуск в Windows PowerShell

Python и Git должны быть доступны в PATH. Активация окружения не обязательна.

```powershell
git clone https://github.com/DaniellFierro/cloud-team-project.git
cd cloud-team-project
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:APP_TITLE = "Cloud Service Catalog"
$env:HOST = "127.0.0.1"
$env:PORT = "5000"
.\.venv\Scripts\python.exe -m app.main
# Проверка из второго терминала
curl.exe -i http://127.0.0.1:5000/health
```

## Конфигурация

| Переменная | По умолчанию | Назначение |
|---|---|---|
| `APP_TITLE` | Cloud Service Catalog | Заголовок HTML; экранируется |
| `HOST` | 0.0.0.0 | Интерфейс прослушивания |
| `PORT` | 5000 | TCP-порт приложения |

`config/example.env` — образец; приложение не загружает `.env` автоматически.
Для проверки только на своём компьютере используйте `HOST=127.0.0.1`.
Если порт занят, задайте, например, `PORT=5050` и используйте тот же порт в запросах.
Для доступа к ВМ через проброс порта сервер внутри ВМ должен слушать `0.0.0.0`.

## Маршруты

| GET | Код | Результат |
|---|---|---|
| `/` | 200 | HTML-страница со ссылками |
| `/health` | 200 | `{"status": "ok"}` |
| `/api/services` | 200 | JSON с IaaS, PaaS, SaaS |
| `/version` | 200 | `{"version":"1.0"}` |
| Неизвестный путь | 404 | `{"error":"not found"}` |

`/health` проверяет доступность процесса, а не целостность каталога. Для проверки данных
обращайтесь к `/api/services`. Каталог должен существовать и содержать корректный JSON.

## Тестирование и разработка

```bash
python -m unittest discover -s tests -v
git diff --check
```

В Windows без активации замените `python` на `.\.venv\Scripts\python.exe`.
Проверяются три основных маршрута, 404, query string, экранирование HTML и заголовки.
Изменения оформляются через [Issues](https://github.com/DaniellFierro/cloud-team-project/issues)
и отдельные ветви. См. [порядок разработки](docs/git-workflow.md).

## Ограничения

Это учебный прототип без аутентификации, HTTPS и операций записи. Для производственного
размещения нужен подходящий серверный стек и дополнительные средства защиты.
Для учебного запуска используется сервер разработки Werkzeug. Секреты, токены и локальные `.env` не публикуются.

## Развертывание на виртуальной машине

Для Ubuntu установите `git python3 python3-pip python3-venv curl`, клонируйте этот
репозиторий и создайте `.venv`, как описано выше. В учебной ВМ пользователь — `daniil`.

```bash
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m unittest discover -s tests -v
sudo install -m 0644 config/cloud-catalog.service /etc/systemd/system/cloud-catalog.service
sudo systemctl daemon-reload
sudo systemctl enable --now cloud-catalog
curl --retry 5 --retry-connrefused --retry-delay 1 -fsS http://127.0.0.1:5000/health
```

Для другого имени пользователя исправьте пути и `User` в unit-файле до установки.
Служба запускает `.venv/bin/python -m app.main` с `HOST=0.0.0.0`, `PORT=5000`.
Windows обращается к `http://127.0.0.1:5000` через NAT VirtualBox в `10.0.2.15:5000`.
Полные команды обновления, диагностики и остановки: [развёртывание на ВМ](docs/vm-deployment.md).

## Запуск в Docker

Docker Engine устанавливается в Ubuntu по [официальной инструкции](https://docs.docker.com/engine/install/ubuntu/).
Проверка: `docker --version` и `sudo docker run --rm hello-world`.
Из корня репозитория выполните:

```bash
sudo docker build --progress=plain -t cloud-catalog:v1 .
sudo docker run -d --name cloud-catalog-docker \
  --restart unless-stopped --read-only --tmpfs /tmp \
  --cap-drop ALL --security-opt no-new-privileges:true \
  -p 8080:5000 -e APP_TITLE="Cloud Service Catalog Docker" cloud-catalog:v1
sudo docker ps
sudo docker logs cloud-catalog-docker
curl --retry 5 --retry-all-errors --retry-delay 1 -fsS http://127.0.0.1:8080/health
curl -fsS http://127.0.0.1:8080/api/services
sudo docker stop cloud-catalog-docker
sudo docker start cloud-catalog-docker
```

Порт 8080 относится к Ubuntu, 5000 — к приложению в контейнере. При настроенном NAT
из Windows используется `http://127.0.0.1:8080`. Служба из работы № 6 продолжает
работать отдельно на 5000. `EXPOSE` в Dockerfile только документирует порт;
публикацию выполняет `-p`. Имя контейнера должно быть свободно для первого `run`;
существующий контейнер запускается командой `start`.

Процесс образа работает как `appuser` (UID 10001). Образ содержит только `app/` и
`requirements.txt`. `.dockerignore` исключает Git, окружения, отчёты и секреты.
`APP_TITLE` — открытый учебный параметр; для реальных секретов нужен отдельный
защищённый механизм передачи. Изменение Dockerfile требует новой сборки и нового
контейнера; `docker restart` существующего контейнера не обновляет образ.
Подробности: [контейнеризация](docs/docker.md).


## Лабораторные работы 9-15

Версия API: 1.0. Версия главной страницы: 1.1. GET /version возвращает {"version":"1.0"}. Каталог работает на Flask. HTTP-тесты обращаются к реальному локальному серверу.

### Настройка облачного хранилища

Создайте учебный bucket в S3-совместимом хранилище. Локально скопируйте .env.example в .env и заполните STORAGE_ENDPOINT, STORAGE_BUCKET, STORAGE_ACCESS_KEY, STORAGE_SECRET_KEY, STORAGE_REGION. Установите зависимости: python -m pip install -r requirements-storage.txt. Запустите python -m app.storage_demo. Программа загружает uploads/test.txt, получает файл обратно и сравнивает байты. В работе № 9 использовался локальный SeaweedFS 4.56, бакет cloud-catalog-lab9 и ключ lab9/test.txt. Не публикуйте .env, ключи и пароли. Проверяйте git status и git check-ignore .env.

### Автоматические проверки

Установка: python -m pip install -r requirements-dev.txt. Локально: python -m ruff check app tests и python -m pytest -q. Workflow [ci.yml](.github/workflows/ci.yml) запускается при push, pull_request и вручную.
[docker-build.yml](.github/workflows/docker-build.yml) собирает образ Buildx без публикации, проверяет docker image inspect и /health. Некорректная инструкция COPY приводит к сбою сборки, исправление - вернуть правильный путь.

### Развёртывание

[deploy.yml](.github/workflows/deploy.yml) предназначен для доступной по SSH учебной ВМ. Нужны DEPLOY_HOST, DEPLOY_USER, DEPLOY_SSH_KEY и DEPLOY_KNOWN_HOSTS в Actions Secrets. На main выполняются тесты, передача файлов и docker compose up -d --build. Порт 5050 привязан к loopback. Проверка через SSH-туннель: ssh -N -L 5050:127.0.0.1:5050 USER@SERVER. Pull Request не развёртывается.

### Kubernetes и IaC

k8s/ содержит Deployment с тремя репликами, health probes и ClusterIP Service (80 → 8000). Контейнер использует PORT=8000. [k8s-ci.yml](.github/workflows/k8s-ci.yml) создаёт временный kind и проверяет /health и /version. infra/ описывает локальный файл Terraform с параметрами project_name, environment, replicas, owner. Команды: terraform fmt, init, validate, plan, apply, destroy (из infra/). State и generated/ не публикуются. Файл .terraform.lock.hcl фиксирует выбранную версию провайдера.

### Итоговый pipeline

[final-ci.yml](.github/workflows/final-ci.yml): unit-tests и iac-check → k8s-smoke. Сначала проверяются исходники и Terraform, затем собирается образ и запускается временный кластер. Постоянный облачный сервер не создаётся. Smoke test подтверждает готовность маршрутов, но не нагрузочную устойчивость. [Успешный прогон с тремя job](https://github.com/DaniellFierro/cloud-team-project/actions/runs/47338524304). История запусков: [Actions](https://github.com/DaniellFierro/cloud-team-project/actions).
