# LocaleCheck

Проверяет перевод интерфейса в JSON без интернета и сторонних библиотек.
Нужен Python 3.9 или новее. Откройте терминал в папке проекта.

    python3 check.py en.json ru.json

В Windows можно заменить python3 на py. Первый файл служит образцом.
В примере ожидается Issues: 0. Удалите {name} в ru.json и повторите запуск.
Строка /welcome: placeholders differ покажет, где потерялась переменная.

Скрипт сравнивает вложенные объекты и массивы по индексам, находит пропущенные
и лишние ключи, смену типа, пустой перевод и разное число переменных вида
{name}. Он не оценивает смысл перевода и не разбирает синтаксис ICU.

## Development

Run python3 -m unittest to test. Exit codes for check.py are 0 for a clean
comparison, 1 for differences and 2 for input errors. For a bug report,
include a minimal pair of anonymized files and expected output.

License: 0BSD
