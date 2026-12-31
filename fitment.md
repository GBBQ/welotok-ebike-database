# Подбор запчастей для электровелосипеда

[Велоток](https://welotok.ru/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=fitment) · [Справочник запчастей](https://welotok.ru/zapchasti/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=fitment) · [Таблица совместимости CSV](fitment.csv) · [Коды ошибок](diagnostics.md)

## Как найти колодки по маркировке суппорта

Сфотографируйте оба суппорта и диска. Сравните индексы буква в букву. У **BR-MT410** в подборке стоит BP-B05S-RX, у **BR-MT420** — BP-D03S-RX и BP-D02S-MX. Название велосипеда и диаметр диска такую разницу не покажут.

> **Проверка диска обязательна.** Например, [Shimano SM-RT26](https://bike.shimano.com/products/components/pdp.P-SM-RT26.html) допускает только органические накладки (Resin). Даже при совпадении суппорта исключите Metal для этого диска. Дополнительно сверьте допустимые сочетания суппорта и диска, ширину дорожки, размер и крепление по документации. Если торможение ослабло или ручка уходит до руля, прекратите поездку и обратитесь в мастерскую.

Таблица отражает **240 сочетаний** для 91 модели суппорта и 15 вариантов колодок Shimano. Данные сверены 31 декабря 2026 года по разделам Compatibility в карточках производителя. Нажмите на артикул, чтобы открыть его источник. Прочерк означает отсутствие данных в этой выборке. Это не запрет и не подтверждение совместимости. Ни одному велосипеду из каталога мы не приписываем эти суппорты без маркировки.

[Как читать маркировку тормозов](https://welotok.ru/zapchasti/tormoznye-kolodki/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=fitment) · [Что делать при скрипе](https://welotok.ru/remont/skripyat-tormoza/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=fitment) · [Если провалилась ручка](https://welotok.ru/remont/provalivaetsya-ruchka-tormoza/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=fitment)

### Как прочитать CSV

Одна строка — одна пара `caliper` и `pad`. Поле `material` означает материал накладки. Область действия `caliper_only` ограничена парой суппорт–колодка. При подборе по таблице не подменяйте точный индекс поиском по префиксу.

```python
import csv

with open("fitment.csv", encoding="utf-8-sig", newline="") as stream:
    pads = [row["pad"] for row in csv.DictReader(stream)
            if row["caliper"] == "BR-MT420" and row["material"] == "resin"]
print(pads)  # ['BP-D03S-RX']
```

## Другие узлы

| Что подбираем | Что нужно проверить | Где чаще всего ошибаются |
|---|---|---|
| [Покрышка](https://welotok.ru/zapchasti/pokryshki/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=fitment) | Полная маркировка, внутренняя ширина обода, посадочный диаметр, конструкция и зазоры | У размера 57-584 первая цифра описывает ширину в мм, вторая — посадочный диаметр в мм. [Справочник Schwalbe](https://www.schwalbe.com/en/technology-faq/tire-sizes/) |
| [Камера](https://welotok.ru/zapchasti/kamery/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=fitment) | Есть ли камера внутри, диапазон размеров, тип и длина вентиля | Обозначение Tubeless Ready не говорит, как собрали конкретное колесо. |
| [Аккумулятор](https://welotok.ru/akkumulyatory/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=fitment) | Заводской номер, химия, номинальное напряжение, допустимый ток, крепление и электронное согласование | Надпись «48 В» не определяет батарею. Получите подтверждение изготовителя по артикулу. |
| [Зарядный блок](https://welotok.ru/akkumulyatory/zaryadka/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=fitment) | Модель батареи и одобренный для неё артикул зарядки | Одинаковые штекеры могут подходить механически. [Предупреждение CPSC](https://www.cpsc.gov/Newsroom/News-Releases/2024/CPSC-Urges-Consumers-to-Not-Buy-or-Use-Universal-Chargers-with-Micromobility-Products-Due-to-Fire-Hazard) |
| [Дисплей](https://welotok.ru/zapchasti/displey/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=fitment) | Модель контроллера, протокол, распиновка по документации, ревизия | Наличие Bluetooth не определяет протокол проводного обмена. |
| [Контроллер](https://welotok.ru/zapchasti/kontroller/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=fitment) | Маркировка блока, дисплей, датчики, ограничения мотора и батареи | Номинал двигателя в ваттах не задаёт допустимый ток системы. |
| [Мотор-колесо](https://welotok.ru/zapchasti/motor-koleso/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=fitment) | Ось и её посадка, сторона установки, тормоз, звёзды, датчики и проводка | Одинаковый обод ещё не означает одинаковую ось. |
| [Ручка газа](https://welotok.ru/zapchasti/ruchka-gaza/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=fitment) | Код узла, свободное место на руле, возврат, доступ к тормозу, электрическая схема | Цвет проводов не подтверждает назначение контакта. |

### Два примера из каталога Велотока

- **[Minako U2 Pro](https://welotok.ru/zapchasti/u2/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=fitment)**. Производитель указывает бескамерные 16×3.0 у [10993](https://minako.ru/product/elektrovelosiped-minako-u2-pro-30ah-red-10993) и [11066](https://minako.ru/product/elektrovelosiped-minako-u2-pro-45ah-purpurnyi-blue-11066). На подержанном велосипеде осмотрите оба колеса, предыдущий владелец мог изменить сборку.
- **[Зарядка Kugoo](https://welotok.ru/akkumulyatory/zaryadka/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=fitment)**. Для [V3](https://kugoo.ru/product/kugoo-v3/) указаны 54,6 В и 2 А, для [V5](https://kugoo.ru/product/kugoo-v5/) — 54,6 В и 3 А. Эти данные описывают штатные блоки. Из них нельзя заключить, что один заменяет другой.

Для мастерской запишите марку и артикул велосипеда, год, передний или задний узел, код снятой детали из заказ-наряда, код предложенной замены и ссылку на таблицу изготовителя. Электрические соединения не проверяйте пробным подключением.

## Суппорты и колодки Shimano

| Код суппорта | Органические · Resin | Металлические · Metal |
|---|---|---|
| BR-4770 | [BP-K05S-RX][K05S-RX] · [BP-L05A-RF][L05A-RF] | [BP-K04S-MX][K04S-MX] · [BP-L04C-MF][L04C-MF] |
| BR-C501 | [BP-B05S-RX][B05S-RX] | — |
| BR-CX77 | [BP-G05S-RX][G05S-RX] | [BP-G04S-MX][G04S-MX] |
| BR-M3050 | [BP-B05S-RX][B05S-RX] | — |
| BR-M315 | [BP-B05S-RX][B05S-RX] | — |
| BR-M355 | [BP-B05S-RX][B05S-RX] | — |
| BR-M365 | [BP-B05S-RX][B05S-RX] | — |
| BR-M375 | [BP-B05S-RX][B05S-RX] | — |
| BR-M395 | [BP-B05S-RX][B05S-RX] | — |
| BR-M4050 | [BP-B05S-RX][B05S-RX] | — |
| BR-M415 | [BP-B05S-RX][B05S-RX] | — |
| BR-M416 | [BP-B05S-RX][B05S-RX] | — |
| BR-M416A | [BP-B05S-RX][B05S-RX] | — |
| BR-M445 | [BP-B05S-RX][B05S-RX] | — |
| BR-M446 | [BP-B05S-RX][B05S-RX] | — |
| BR-M447 | [BP-B05S-RX][B05S-RX] | — |
| BR-M465 | [BP-B05S-RX][B05S-RX] | — |
| BR-M475 | [BP-B05S-RX][B05S-RX] | — |
| BR-M485 | [BP-B05S-RX][B05S-RX] | — |
| BR-M486 | [BP-B05S-RX][B05S-RX] | — |
| BR-M495 | [BP-B05S-RX][B05S-RX] | — |
| BR-M525 | [BP-B05S-RX][B05S-RX] | — |
| BR-M575 | [BP-B05S-RX][B05S-RX] | — |
| BR-M6000 | [BP-G05S-RX][G05S-RX] · [BP-J05A-RF][J05A-RF] | [BP-G04S-MX][G04S-MX] · [BP-J04C-MF][J04C-MF] |
| BR-M6100 | [BP-G05S-RX][G05S-RX] · [BP-J05A-RF][J05A-RF] | [BP-G04S-MX][G04S-MX] · [BP-J04C-MF][J04C-MF] |
| BR-M6120 | [BP-D03S-RX][D03S-RX] | [BP-D02S-MX][D02S-MX] |
| BR-M615 | [BP-G05S-RX][G05S-RX] · [BP-J05A-RF][J05A-RF] | [BP-G04S-MX][G04S-MX] · [BP-J04C-MF][J04C-MF] |
| BR-M6200 | [BP-G05S-RX][G05S-RX] · [BP-J05A-RF][J05A-RF] | [BP-G04S-MX][G04S-MX] · [BP-J04C-MF][J04C-MF] |
| BR-M6220 | [BP-D03S-RX][D03S-RX] | [BP-D02S-MX][D02S-MX] |
| BR-M640 | [BP-D03S-RX][D03S-RX] · [BP-H03A-RF][H03A-RF] | [BP-D02S-MX][D02S-MX] · [BP-H03C-MF][H03C-MF] |
| BR-M666 | [BP-G05S-RX][G05S-RX] · [BP-J05A-RF][J05A-RF] | [BP-G04S-MX][G04S-MX] · [BP-J04C-MF][J04C-MF] |
| BR-M675 | [BP-G05S-RX][G05S-RX] · [BP-J05A-RF][J05A-RF] | [BP-G04S-MX][G04S-MX] · [BP-J04C-MF][J04C-MF] |
| BR-M7000 | [BP-G05S-RX][G05S-RX] · [BP-J05A-RF][J05A-RF] | [BP-G04S-MX][G04S-MX] · [BP-J04C-MF][J04C-MF] |
| BR-M7100 | [BP-G05S-RX][G05S-RX] · [BP-J05A-RF][J05A-RF] | [BP-G04S-MX][G04S-MX] · [BP-J04C-MF][J04C-MF] |
| BR-M7110 | [BP-L05A-RF][L05A-RF] | [BP-L04C-MF][L04C-MF] |
| BR-M7120 | [BP-D03S-RX][D03S-RX] · [BP-N03A-RF][N03A-RF] | [BP-D02S-MX][D02S-MX] · [BP-N04C-MF][N04C-MF] |
| BR-M785 | [BP-G05S-RX][G05S-RX] · [BP-J05A-RF][J05A-RF] | [BP-G04S-MX][G04S-MX] · [BP-J04C-MF][J04C-MF] |
| BR-M8000 | [BP-G05S-RX][G05S-RX] · [BP-J05A-RF][J05A-RF] | [BP-G04S-MX][G04S-MX] · [BP-J04C-MF][J04C-MF] |
| BR-M8020 | [BP-D03S-RX][D03S-RX] · [BP-H03A-RF][H03A-RF] | [BP-D02S-MX][D02S-MX] · [BP-H03C-MF][H03C-MF] |
| BR-M810 | [BP-D03S-RX][D03S-RX] | [BP-D02S-MX][D02S-MX] |
| BR-M8100 | [BP-G05S-RX][G05S-RX] · [BP-J05A-RF][J05A-RF] | [BP-G04S-MX][G04S-MX] · [BP-J04C-MF][J04C-MF] |
| BR-M8110 | [BP-K05S-RX][K05S-RX] · [BP-L05A-RF][L05A-RF] | [BP-K04S-MX][K04S-MX] · [BP-L04C-MF][L04C-MF] |
| BR-M8120 | [BP-D03S-RX][D03S-RX] · [BP-N03A-RF][N03A-RF] | [BP-D02S-MX][D02S-MX] · [BP-N04C-MF][N04C-MF] |
| BR-M820 | [BP-D03S-RX][D03S-RX] · [BP-H03A-RF][H03A-RF] | [BP-D02S-MX][D02S-MX] · [BP-H03C-MF][H03C-MF] |
| BR-M9000 | [BP-G05S-RX][G05S-RX] · [BP-J05A-RF][J05A-RF] | [BP-G04S-MX][G04S-MX] · [BP-J04C-MF][J04C-MF] |
| BR-M9020 | [BP-G05S-RX][G05S-RX] · [BP-J05A-RF][J05A-RF] | [BP-G04S-MX][G04S-MX] · [BP-J04C-MF][J04C-MF] |
| BR-M9100 | [BP-K05S-RX][K05S-RX] | [BP-K04S-MX][K04S-MX] |
| BR-M9110 | [BP-K05S-RX][K05S-RX] | [BP-K04S-MX][K04S-MX] |
| BR-M9120 | [BP-N03A-RF][N03A-RF] | [BP-N04C-MF][N04C-MF] |
| BR-M9200 | [BP-K05S-RX][K05S-RX] | [BP-K04S-MX][K04S-MX] |
| BR-M985 | [BP-G05S-RX][G05S-RX] · [BP-J05A-RF][J05A-RF] | [BP-G04S-MX][G04S-MX] · [BP-J04C-MF][J04C-MF] |
| BR-M987 | [BP-G05S-RX][G05S-RX] · [BP-J05A-RF][J05A-RF] | [BP-G04S-MX][G04S-MX] · [BP-J04C-MF][J04C-MF] |
| BR-MT200 | [BP-B05S-RX][B05S-RX] | — |
| BR-MT400 | [BP-B05S-RX][B05S-RX] | — |
| BR-MT410 | [BP-B05S-RX][B05S-RX] | — |
| BR-MT420 | [BP-D03S-RX][D03S-RX] | [BP-D02S-MX][D02S-MX] |
| BR-MT500 | [BP-B05S-RX][B05S-RX] | — |
| BR-MT520 | [BP-D03S-RX][D03S-RX] | [BP-D02S-MX][D02S-MX] |
| BR-MT600 | [BP-G05S-RX][G05S-RX] · [BP-J05A-RF][J05A-RF] | [BP-G04S-MX][G04S-MX] · [BP-J04C-MF][J04C-MF] |
| BR-MT620 | [BP-D03S-RX][D03S-RX] | [BP-D02S-MX][D02S-MX] |
| BR-MT805 | [BP-K05S-RX][K05S-RX] · [BP-L05A-RF][L05A-RF] | [BP-K04S-MX][K04S-MX] · [BP-L04C-MF][L04C-MF] |
| BR-R317 | [BP-G05S-RX][G05S-RX] | [BP-G04S-MX][G04S-MX] |
| BR-R517 | [BP-G05S-RX][G05S-RX] | [BP-G04S-MX][G04S-MX] |
| BR-R7070 | [BP-K05S-RX][K05S-RX] · [BP-L05A-RF][L05A-RF] | [BP-K04S-MX][K04S-MX] · [BP-L04C-MF][L04C-MF] |
| BR-R7170 | [BP-K05S-RX][K05S-RX] · [BP-L05A-RF][L05A-RF] | [BP-K04S-MX][K04S-MX] · [BP-L04C-MF][L04C-MF] |
| BR-R785 | [BP-G05S-RX][G05S-RX] · [BP-J05A-RF][J05A-RF] | [BP-G04S-MX][G04S-MX] · [BP-J04C-MF][J04C-MF] |
| BR-R8070 | [BP-K05S-RX][K05S-RX] · [BP-L05A-RF][L05A-RF] | [BP-K04S-MX][K04S-MX] · [BP-L04C-MF][L04C-MF] |
| BR-R8170 | [BP-K05S-RX][K05S-RX] · [BP-L05A-RF][L05A-RF] | [BP-K04S-MX][K04S-MX] · [BP-L04C-MF][L04C-MF] |
| BR-R9170 | [BP-K05S-RX][K05S-RX] · [BP-L05A-RF][L05A-RF] | [BP-K04S-MX][K04S-MX] · [BP-L04C-MF][L04C-MF] |
| BR-R9270 | [BP-K05S-RX][K05S-RX] · [BP-L05A-RF][L05A-RF] | [BP-K04S-MX][K04S-MX] · [BP-L04C-MF][L04C-MF] |
| BR-RS305 | [BP-K05S-RX][K05S-RX] · [BP-L05A-RF][L05A-RF] | [BP-K04S-MX][K04S-MX] · [BP-L04C-MF][L04C-MF] |
| BR-RS405 | [BP-K05S-RX][K05S-RX] · [BP-L05A-RF][L05A-RF] | [BP-K04S-MX][K04S-MX] · [BP-L04C-MF][L04C-MF] |
| BR-RS505 | [BP-K05S-RX][K05S-RX] · [BP-L05A-RF][L05A-RF] | [BP-K04S-MX][K04S-MX] · [BP-L04C-MF][L04C-MF] |
| BR-RS785 | [BP-G05S-RX][G05S-RX] · [BP-J05A-RF][J05A-RF] | [BP-G04S-MX][G04S-MX] · [BP-J04C-MF][J04C-MF] |
| BR-RS805 | [BP-K05S-RX][K05S-RX] · [BP-L05A-RF][L05A-RF] | [BP-K04S-MX][K04S-MX] · [BP-L04C-MF][L04C-MF] |
| BR-RX400 | [BP-K05S-RX][K05S-RX] · [BP-L05A-RF][L05A-RF] | [BP-K04S-MX][K04S-MX] · [BP-L04C-MF][L04C-MF] |
| BR-RX410 | [BP-K05S-RX][K05S-RX] · [BP-L05A-RF][L05A-RF] | [BP-K04S-MX][K04S-MX] · [BP-L04C-MF][L04C-MF] |
| BR-RX810 | [BP-K05S-RX][K05S-RX] · [BP-L05A-RF][L05A-RF] | [BP-K04S-MX][K04S-MX] · [BP-L04C-MF][L04C-MF] |
| BR-RX820 | [BP-K05S-RX][K05S-RX] · [BP-L05A-RF][L05A-RF] | [BP-K04S-MX][K04S-MX] · [BP-L04C-MF][L04C-MF] |
| BR-S700 | [BP-G05S-RX][G05S-RX] · [BP-J05A-RF][J05A-RF] | [BP-G04S-MX][G04S-MX] · [BP-J04C-MF][J04C-MF] |
| BR-S7000 | [BP-G05S-RX][G05S-RX] | [BP-G04S-MX][G04S-MX] |
| BR-T615 | [BP-B05S-RX][B05S-RX] | — |
| BR-T675 | [BP-B05S-RX][B05S-RX] | — |
| BR-TX805 | [BP-B05S-RX][B05S-RX] | — |
| BR-U5000 | [BP-K05S-RX][K05S-RX] · [BP-L05A-RF][L05A-RF] | [BP-K04S-MX][K04S-MX] · [BP-L04C-MF][L04C-MF] |
| BR-U6030-F | [BP-B05S-RX][B05S-RX] | — |
| BR-U6030-R | [BP-B05S-RX][B05S-RX] | — |
| BR-U8000 | [BP-G05S-RX][G05S-RX] · [BP-J05A-RF][J05A-RF] | [BP-G04S-MX][G04S-MX] · [BP-J04C-MF][J04C-MF] |
| BR-U8010 | [BP-K05S-RX][K05S-RX] · [BP-L05A-RF][L05A-RF] | [BP-K04S-MX][K04S-MX] |
| BR-U8020 | [BP-D03S-RX][D03S-RX] · [BP-N03A-RF][N03A-RF] | [BP-D02S-MX][D02S-MX] · [BP-N04C-MF][N04C-MF] |
| BR-UR300 | [BP-B05S-RX][B05S-RX] | — |

[B05S-RX]: https://bike.shimano.com/products/service-and-upgrade-parts/pdp.P-BP-B05S-RX.html
[D02S-MX]: https://bike.shimano.com/products/service-and-upgrade-parts/pdp.P-BP-D02S-MX.html
[D03S-RX]: https://bike.shimano.com/products/service-and-upgrade-parts/pdp.P-BP-D03S-RX.html
[G04S-MX]: https://bike.shimano.com/products/service-and-upgrade-parts/pdp.P-BP-G04S-MX.html
[G05S-RX]: https://bike.shimano.com/products/service-and-upgrade-parts/pdp.P-BP-G05S-RX.html
[H03A-RF]: https://bike.shimano.com/products/service-and-upgrade-parts/pdp.P-BP-H03A-RF.html
[H03C-MF]: https://bike.shimano.com/products/service-and-upgrade-parts/pdp.P-BP-H03C-MF.html
[J04C-MF]: https://bike.shimano.com/products/service-and-upgrade-parts/pdp.P-BP-J04C-MF.html
[J05A-RF]: https://bike.shimano.com/products/service-and-upgrade-parts/pdp.P-BP-J05A-RF.html
[K04S-MX]: https://bike.shimano.com/products/service-and-upgrade-parts/pdp.P-BP-K04S-MX.html
[K05S-RX]: https://bike.shimano.com/products/service-and-upgrade-parts/pdp.P-BP-K05S-RX.html
[L04C-MF]: https://bike.shimano.com/products/service-and-upgrade-parts/pdp.P-BP-L04C-MF.html
[L05A-RF]: https://bike.shimano.com/products/service-and-upgrade-parts/pdp.P-BP-L05A-RF.html
[N03A-RF]: https://bike.shimano.com/products/service-and-upgrade-parts/pdp.P-BP-N03A-RF.html
[N04C-MF]: https://bike.shimano.com/products/service-and-upgrade-parts/pdp.P-BP-N04C-MF.html
