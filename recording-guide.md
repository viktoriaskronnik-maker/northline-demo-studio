# Запись туториала: шпаргалка

Сайт: https://viktoriaskronnik-maker.github.io/northline-demo-studio/
Репозиторий: https://github.com/viktoriaskronnik-maker/northline-demo-studio

## Состояния

- **before** — в `<head>` только комментарий-маркер, кода Tiny Ant нет.
  Сайт отдан вам в этом состоянии.
- **after** — под маркером стоит строка Tiny Ant на всех четырёх страницах.

## Вставка кода (то, что снимаем)

1. В репозитории нажмите клавишу `.` — откроется редактор github.dev в браузере.
2. В `index.html` найдите строку
   `<!-- Tiny Ant: paste the one line from Settings here -->`
   и вставьте под ней строку из Tiny Ant.
3. То же в `services.html`, `pricing.html`, `privacy.html`.
4. Слева откройте Source Control, впишите сообщение `Add Tiny Ant` и нажмите
   Commit & Push. Это один коммит на все четыре файла.
5. Через 40–60 секунд обновите сайт (Ctrl+F5).

Альтернатива без github.dev: на странице файла нажать карандаш (Edit), вставить
строку, Commit changes. Тогда получится четыре отдельных коммита.

## Возврат к before для нового дубля

GitHub → Commits → коммит `Add Tiny Ant` → `...` → Revert.
Либо просто удалить строку в редакторе и сделать коммит.

## Проверка в Tiny Ant

Tiny Ant → Visitors → 7 days. Визит появляется не мгновенно, дайте минуту.
Домашний или мобильный визит может остаться без названия компании — это
нормальный результат: Visitors определяет организацию по сети посетителя.
