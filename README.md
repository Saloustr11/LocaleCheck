# LocaleCheck 0.2.0

Check JSON translations locally with Python 3.9+ and no dependencies.
Use the first file as the reference. On Windows, replace python3 with py.

    python3 check.py en.json ru.json
    python3 check.py en.json .
    python3 check.py en.json ru.json --json

The second command checks every *.json file in the current folder, skipping
the reference. Folders are scanned one level deep. You can mix files and
folders. Repeated paths are checked once.

## Try a failure

Copy ru.json to demo.json and remove {name} from the greeting in the copy.
Run python3 check.py en.json demo.json and expect this output.

    demo.json: /welcome: placeholders differ
    Files: 1 | Issues: 1 | Errors: 0

Checks cover missing and extra keys, empty translations, type changes,
nested objects, array positions and counts of simple {name} tokens.
Duplicate keys are input errors. ICU syntax and meaning are outside scope.

## Automation

Run python3 -m unittest -v to test. Exit codes are 0 for success, 1 for
translation issues and 2 for input errors. With --json, files maps each
readable translation to its issues, errors maps failed inputs to messages,
and issues counts translation problems. Check errors even when issues is zero.

## По-русски

Скачайте файлы проекта в одну папку и откройте в ней терминал.
Первая команда выше проверяет русский перевод по английскому образцу.
Вторая проверяет все JSON-файлы в папке без вложенных каталогов.
Третья выдаёт отчёт в формате JSON. Файлы остаются на устройстве.

В сообщении /menu/save: missing путь указывает на отсутствующий ключ save
в разделе menu. Если видите placeholders differ, сравните переменные
в фигурных скобках. Если видите duplicate key, устраните повтор ключа.

Для сообщения об ошибке приложите два небольших обезличенных примера,
команду запуска и ожидаемый результат.

License: 0BSD

## Offline browser checker / Проверка в браузере

Download [localecheck.html](localecheck.html) and open the saved file in a
modern browser. Paste the original and translation as JSON. No server,
network, Python or packages required. Run the core tests with `node test_web.js`
(Node 18+). The browser uses JSON.parse, so duplicate keys keep the last
value and integers and decimals share a numeric type. Use the CLI for strict checks.

Скачайте файл localecheck.html и откройте его в современном браузере.
Нажмите «Загрузить пример» или вставьте два JSON-текста и нажмите «Проверить».
Для проверки повторяющихся ключей используйте версию на Python.
