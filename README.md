# ЛР №9: GitHub Actions

Структура репозитория:
```
.github/workflows/run-tests.yml
requirements.txt
lab5/test_api.py          # API-тесты (requests + pytest)
lab6/calculator.py
lab6/test_calculator.py   # unit-тесты
```
Если в корне тесты импортируют `calculator`, добавьте файл `pytest.ini`:
```
[pytest]
pythonpath = lab6
testpaths = lab5 lab6
```
Selenium-тесты на ubuntu-latest: Chrome уже установлен, но нужен headless:
`options.add_argument("--headless=new")`, `--no-sandbox`, `--disable-dev-shm-usage`.

Команды:
```
git init && git add . && git commit -m "Add autotests and CI"
git branch -M main
git remote add origin https://github.com/<user>/<repo>.git
git push -u origin main
```
Затем вкладка Actions -> зелёная галочка -> скриншот в отчёт.
