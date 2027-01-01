[![Велоток • база электровелосипедов России](welotok.svg)](https://welotok.ru/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=banner)

# Электровелосипеды в России · Велоток

[Подбор модели](https://welotok.ru/podbor/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=readme) · [Сравнение](https://welotok.ru/sravnenie/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=readme) · [Справочник владельца](https://welotok.ru/spravochnik/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=readme) · [Новости](https://welotok.ru/novosti/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=readme) · [English](English.md)

На сколько тяжелее Minako U2 Pro с батареей 45 А·ч, чем версия на 30 А·ч? Хватит ли заряда на смену? Что означает код 21 именно на вашем дисплее? Здесь собраны [данные Велотока](https://welotok.ru/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=readme) для проверки конкретной комплектации, расчёта поездки и подбора деталей. В карточках есть ссылки на поставщиков, даты цен и объяснение расхождений в заявленном пробеге.

<!-- facts -->
**Срез каталога от 2026-12-31**

| Комплектации | С ценой | Страницы сайта | Расшифровки кодов | Пары «суппорт и колодки» |
| ---: | ---: | ---: | ---: | ---: |
| 46 | 45 | 132 | 84 | 240 |
<!-- /facts -->

## Пять исследований Велотока · 1 января 2027

[Все работы](https://welotok.ru/dannye/#studies) · [Результаты JSON](research-2027-01-01.json) · [Скрипт расчёта](research-2027-01-01.mjs) · [Фиксированная версия данных](https://github.com/GBBQ/welotok-ebike-database/tree/39d2dc947d70772b34135e7f277a000faae3c2e9)

Срез на 31 декабря 2026 года. Единица подсчёта указана в каждом выводе. Пробег взят из описаний, время зарядки рассчитано при постоянном токе. Дорожных заездов и замеров зарядки в этих работах не было.

| Исследование | Что выяснили | Исходные данные |
| --- | --- | --- |
| [Велосипеды до 30 кг со съёмной батареей](https://welotok.ru/dannye/massa-i-semnaya-batareya/) | Из 39 версий с числовой массой восемь укладываются в 30 кг. У семи из восьми подтверждена съёмность. | [46 версий](https://github.com/GBBQ/welotok-ebike-database/blob/39d2dc947d70772b34135e7f277a000faae3c2e9/bikes.json) |
| [Пробег на 1 800 Вт·ч](https://welotok.ru/dannye/probeg-1800-vt-ch/) | Из десяти версий на 60 В и 30 А·ч у четырёх заявлено до 60 км, у пяти до 100 км. В одной карточке фигурируют 70 и 100 км. | [46 версий](https://github.com/GBBQ/welotok-ebike-database/blob/39d2dc947d70772b34135e7f277a000faae3c2e9/bikes.json) |
| [Ток штатной зарядки и время](https://welotok.ru/dannye/vremya-shtatnoy-zaryadki/) | Для 31 комплектации медиана отношения ёмкости к току равна 400 минутам. В шести случаях результат превышает восемь часов. | [46 версий](https://github.com/GBBQ/welotok-ebike-database/blob/39d2dc947d70772b34135e7f277a000faae3c2e9/bikes.json) |
| [Повторяющиеся коды ошибок](https://welotok.ru/dannye/sovpadeniya-kodov-oshibok/) | Точное совпадение между системами есть у 8 из 84 записей. Поиск только по числу увеличивает охват таких совпадений до 17 строк. | [84 записи](https://github.com/GBBQ/welotok-ebike-database/blob/39d2dc947d70772b34135e7f277a000faae3c2e9/diagnostics.json) |
| [Колодки Shimano](https://welotok.ru/dannye/kolodki-shimano/) | Для 31 из 91 суппорта есть только один артикул среди 15 изученных. Для 44 суппортов нашлось по четыре. | [240 пар](https://github.com/GBBQ/welotok-ebike-database/blob/39d2dc947d70772b34135e7f277a000faae3c2e9/fitment.json) |

### Как воспроизвести результаты

Нужен Node.js 18 или новее. Для проверки исходного среза распакуйте [архив 39d2dc9](https://github.com/GBBQ/welotok-ebike-database/archive/39d2dc947d70772b34135e7f277a000faae3c2e9.zip) и передайте путь к папке с файлами bikes.json, diagnostics.json и fitment.json. Сохраните скрипт из текущей версии репозитория рядом с папкой.

```sh
node research-2027-01-01.mjs ./welotok-ebike-database-39d2dc947d70772b34135e7f277a000faae3c2e9 --check > results.json
```

Без аргументов скрипт читает файлы рядом с собой. При обновлении каталога значения могут измениться. В JSON поле `mass` содержит накопительные группы по массе, `range` сохраняет заявления дословно, `route` задаёт сценарии с резервом 20 %, `charge` показывает время в часах. Поля `exact` и `simplified` сравнивают способы поиска кодов, `pads` группирует суппорты по числу артикулов. Совместимость с диском требует отдельной проверки.

## С чего начать

| Задача | Открыть | Скачать данные |
| --- | --- | --- |
| Сравнить цену, батарею, колёса, тормоза и массу | [Карточки всех версий](catalog.md) | [CSV](bikes.csv) · [JSON](bikes.json) |
| Проверить, когда и у кого видели цену | [Как читать историю](data-guide.md#цены) | [Наблюдения](prices.csv) |
| Решить, стоит ли доплачивать за 45 А·ч | [Три пары велосипедов, методика и источники](range-cost.md) · [Свой маршрут](https://welotok.ru/dannye/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=readme_range#trip) | [12 расчётов по ценам 30.12.2026](range-cost-2026-12-30.csv) |
| Проверить размер камеры, длину цепи и другие параметры перед покупкой | [Подбор расходников на Велотоке](https://welotok.ru/zapchasti/rashodniki/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=readme_parts) | [Памятка по 31 позиции](parts-checklist.csv) |
| Оценить пробег, затраты на зарядку и содержание | [Четыре расчёта с примерами](calculations.md) | [Python](range_calc.py) · [JavaScript](range_calc.js) |
| Разобраться в коде ошибки по модели дисплея | [Справочник кодов](diagnostics.md) | [CSV](diagnostics.csv) · [JSON](diagnostics.json) |
| Найти колодки по маркировке суппорта | [Таблица Shimano и подбор других деталей](fitment.md) | [CSV](fitment.csv) · [JSON](fitment.json) |
| Осмотреть велосипед перед покупкой | [Чек-лист на двух листах A4](buyer-checklist.pdf) | [Печатная версия](https://raw.githubusercontent.com/GBBQ/welotok-ebike-database/main/buyer-checklist.pdf) |
| Расшифровать обозначение в паспорте | [Словарь EN → RU](glossary.md) | [Указатель материалов](directory.md) |
| Найти статью по симптому или модели | [Разделы сайта](directory.md) | [CSV](pages.csv) · [JSON](pages.json) |

**Без интернета.** [Скачайте архив](https://github.com/GBBQ/welotok-ebike-database/archive/refs/heads/main.zip), распакуйте целиком и откройте `explorer.html` в браузере. Оставьте `snapshot.js` рядом. Выберите до трёх версий, задайте свой расход и резерв. В сравнении можно оставить только различия. Для перехода к обзорам понадобится интернет.

## В чём разница между двумя Minako U2 Pro

В срезе за декабрь 2026 года встречаются две версии с похожими названиями. При одинаковом напряжении запас энергии у них отличается в полтора раза. Для примера возьмём расход 25 Вт·ч/км и оставим в батарее 20 %.

| Комплектация | Номинальная энергия | Масса по каталогу | Расчёт с резервом |
| --- | ---: | ---: | ---: |
| [30 А·ч · 10993](https://welotok.ru/modeli/minako-u2-pro/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=example#min30) | 1 800 Вт·ч | 85 кг | 57,6 км |
| [45 А·ч · 11066](https://welotok.ru/modeli/minako-u2-pro/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=example#min45) | 2 700 Вт·ч | 90 кг | 86,4 км |

Для маршрута на 60 км при заданных условиях первой версии не хватает 2,4 км до цели с резервом. Для второй расчёт даёт ещё 26,4 км. На подъёмах, при встречном ветре и на холоде расход может вырасти. Проверьте его на своём маршруте, прежде чем планировать поездку. [Посчитать другой сценарий на Велотоке](https://welotok.ru/kalkulyator/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=example)

![Как меняется расчётный пробег при росте расхода с 20 до 30 Вт·ч на километр](range.svg)

## Почему важна маркировка

- **Код 21.** В [руководствах из подборки](diagnostics.md) для Bafang DP C18.CAN BUS речь о датчике скорости, а у Ride1UP Turris о питании. Для поиска сохраните буквы и начальные нули кода.
- **BR-MT410 и BR-MT420.** Разница в одной цифре меняет [перечень колодок](fitment.md). Сверьте также материал, допустимый для вашего диска. Данные не устанавливают, какой суппорт поставили на конкретный велосипед.
- **«До 100 км» и «100 или 120 км».** В строках сохранены заявления источника. Для расчёта поездки используйте ёмкость, напряжение и измеренный расход. Цены зависят от даты, способа оплаты и наличия.

## Использование данных

[Описание полей и запросы SQL](data-guide.md) · [JSON Schema](bikes.schema.json) · [Сводка](summary.json) · [Проверка и обновление](CONTRIBUTING.md) · [Контрольные суммы](SHA256SUMS)

Python 3.10+ без сторонних пакетов. Выполняйте команды из распакованной папки проекта.

```sh
python verify.py --sqlite welotok.db
python range_calc.py range 60 30 25 20
```

Пример поиска версий, для которых в источнике явно указаны съёмная батарея и масса до 30 кг.

```python
import json
from pathlib import Path

bikes = json.loads(Path("bikes.json").read_text(encoding="utf-8"))
for bike in bikes:
    kg = bike["mass_kg"]
    if bike["removable"] is True and kg is not None and kg <= 30:
        print(bike["name"], kg, bike["energy_wh"], bike["url"])
```

## Источники и исправления

[Велоток](https://welotok.ru/o-proekte/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=readme) публикует [исходный каталог](https://welotok.ru/catalog.json), [указатель](https://welotok.ru/llms.txt) и [карту сайта](https://welotok.ru/sitemap.xml). В базе сохраняется прямая ссылка на конкретную версию. При цитировании указывайте комплектацию, дату, страницу Велотока и первичный документ. Некоторые ссылки из каталога могут быть партнёрскими.

Если нашли расхождение, [сообщите модель, артикул и источник](https://github.com/GBBQ/welotok-ebike-database/issues/new). Скрывайте серийные номера, адреса и данные заказа. [Порядок исправления](CONTRIBUTING.md) объясняет, как обновить записи, сохранив историю.

*Welotok · Russian e-bike database. Configuration-level specifications, dated price observations, display-specific error codes, brake pad compatibility and offline tools. [English guide](English.md).*
