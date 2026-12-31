# 30 или 45 А·ч. Когда оправдана доплата за запас хода

[Интерактивный расчёт на Велотоке](https://welotok.ru/dannye/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=range_cost#trip) · [12 строк в CSV](range-cost-2026-12-30.csv) · [Исходный срез от 30 декабря 2026 года](https://github.com/GBBQ/welotok-ebike-database/commit/622b700e3680e39435a7a2f6619512b6d52debc4) · [Текущий каталог](catalog.md)

Если на смену вместе с дорогой домой уходит 60 км, вопрос о батарее решает расход энергии. При 24 Вт·ч/км аккумулятора 60 В на 30 А·ч по расчёту хватит ровно на этот маршрут с резервом 20 %. При 25 Вт·ч/км придётся сократить путь на 2,4 км или найти зарядку. Сколько стоит избежать такой остановки?

Редакция [Велотока](https://welotok.ru/dannye/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=range_cost) сравнила три пары готовых велосипедов. При расходе 25 Вт·ч/км и резерве 20 % старшая версия даёт **28,8 дополнительных километра** на одном заряде. У двух Wenbox каждый такой километр запаса обходится в **320,83 ₽** доплаты при покупке, у Minako — в **360,76 ₽**. Это разница цен, распределённая по прибавке дальности. Для оценки расходов на каждый пройденный километр используйте [стоимость владения](https://welotok.ru/raschety/stoimost-vladeniya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=range_cost).

## Цены и источники

Цены по состоянию на 30 декабря 2026 года. Название модели ведёт на обзор Велотока, каждая цена — на карточку соответствующего поставщика. Карточка может измениться после даты среза.

| Модель | 30 А·ч | 45 А·ч | Доплата | Масса по каталогу | За 1 км запаса |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Wenbox U-2 Pro](https://welotok.ru/modeli/wenbox-u2-pro/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=range_cost) | [99 000 ₽](https://wenbox.pro/products/wenbox-u-2-pro-30ah) | [108 240 ₽](https://wenbox.pro/products/wenbox-u-2-pro-45ah) | 9 240 ₽ | 95 → 95 кг | 320,83 ₽ |
| [Wenbox U-5](https://welotok.ru/modeli/wenbox-u5/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=range_cost) | [89 760 ₽](https://wenbox.pro/products/wenbox-u-5-30ah) | [99 000 ₽](https://wenbox.pro/products/wenbox-u-5-45ah) | 9 240 ₽ | 75 → 82 кг | 320,83 ₽ |
| [Minako U2 Pro](https://welotok.ru/modeli/minako-u2-pro/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=range_cost) | [74 500 ₽](https://minako.ru/product/elektrovelosiped-minako-u2-pro-30ah-red-10993) | [84 890 ₽](https://minako.ru/product/elektrovelosiped-minako-u2-pro-45ah-purpurnyi-blue-11066) | 10 390 ₽ | 85 → 90 кг | 360,76 ₽ |

Меньшая доплата внутри пары ещё не означает более дешёвый велосипед. За 45 А·ч у Minako просили на **14 110 ₽ меньше**, чем у Wenbox U-5, хотя шаг с 30 до 45 А·ч у Minako стоил на **1 150 ₽ больше**. Сравнивайте сначала итоговый бюджет, затем пользу от увеличения ёмкости внутри выбранной модели. У Minako в расчёт вошли артикулы 10993 и 11066, без версии Premium.

## Почему расход меняет ответ

Номинальная энергия равна напряжению, умноженному на ёмкость. В каждой паре разница составляет 60 × (45 − 30) = 900 Вт·ч. После резерва в 20 % для движения остаётся дополнительно 720 Вт·ч. Делим на расход энергии, а затем делим доплату на полученную дальность.

| Расход, Вт·ч/км | 30 А·ч, км | 45 А·ч, км | Прибавка, км | Обе Wenbox, ₽/км запаса | Minako, ₽/км запаса |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 20 | 72 | 108 | 36 | 256,67 | 288,61 |
| 25 | 57,6 | 86,4 | 28,8 | 320,83 | 360,76 |
| 30 | 48 | 72 | 24 | 385,00 | 432,92 |
| 35 | 41,14 | 61,71 | 20,57 | 449,17 | 505,07 |

Поездка на 60 км при 35 Вт·ч/км оставляет у 45 А·ч лишь 1,71 км до границы резерва. При 36 Вт·ч/км даже старшая версия достигает этой границы ровно на финише. При большем расходе стоит заранее найти место для подзарядки. Фактический результат зависит от температуры, покрытия, нагрузки, состояния батареи и скорости.

## Как повторить расчёт

В [датированном JSON](https://raw.githubusercontent.com/GBBQ/welotok-ebike-database/622b700e3680e39435a7a2f6619512b6d52debc4/bikes.json) была 41 комплектация, у 40 имелась цена. Ключ модели — часть `name` до первого разделителя ` · `. Для каждой пары нужны цены за одно число на одном домене продавца, одинаковые напряжение, описание колёс, тормозов, штатной зарядки и предельная нагрузка. В расчёт берём разные ёмкости. Записи без необходимых полей и с пометкой об отсутствии в продаже исключены.

Пример для Python 3.10+ без пакетов. Скачайте именно [bikes.csv этого среза](https://raw.githubusercontent.com/GBBQ/welotok-ebike-database/622b700e3680e39435a7a2f6619512b6d52debc4/bikes.csv) под именем `bikes-2026-12-30.csv` рядом с расчётной таблицей. Текущая выгрузка со временем изменится.

```python
import csv
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path

def read(name):
    with Path(name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))

bikes = {r["id"]: r for r in read("bikes-2026-12-30.csv")}
for row in read("range-cost-2026-12-30.csv"):
    a, b = bikes[row["small_id"]], bikes[row["large_id"]]
    price = D(b["price_rub"]) - D(a["price_rub"])
    energy = D(b["energy_wh"]) - D(a["energy_wh"])
    usable = energy * (1 - D(row["reserve_pct"]) / 100)
    gain = usable / D(row["consumption_wh_per_km"])
    amount = (price / gain).quantize(D("0.01"), rounding=ROUND_HALF_UP)
    assert amount == D(row["rub_per_extra_km"])
    print(row["model"], row["consumption_wh_per_km"], amount)
```

В таблице поля `small_` и `large_` относятся к младшей и старшей версиям. Поле `extra_range_km` округлено до тысячных для выгрузки. При вычислении `rub_per_extra_km` используется полная точность. Файл содержит три пары и четыре сценария для каждой, всего 12 строк. Это шесть исходных цен. Сценарии с разным расходом повторно используют те же наблюдения.

## Ограничения

- В [Minako Monster Pro](https://welotok.ru/modeli/minako-monster/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=range_cost) при переходе с 21 на 30 А·ч одновременно меняются ток штатной зарядки и предельная нагрузка. [ACID E8](https://welotok.ru/modeli/acid-e8/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=range_cost) представлен предложениями разных продавцов. Обе пары исключены.
- При совпадении основных полей у комплектов могут отличаться цвет, масса и другие детали. Из разницы цен нельзя вывести цену отдельно продаваемой батареи. Масса взята из каталога, контрольное взвешивание не проводилось.
- Резерв задан от номинальной энергии. Модель не учитывает снижение доступной ёмкости, а для разных масс использует одинаковый расход. Заводские заявления о дальности не использованы. Оба предложения Wenbox происходят с одного сайта, переносить их на весь рынок нельзя.

[Страница исследования](https://welotok.ru/dannye/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=range_cost) · [Актуальные комплектации](https://welotok.ru/catalog.json) · [Наборы данных](data-guide.md) · [Калькуляторы для Python и JavaScript](calculations.md)
