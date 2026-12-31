# Что означает код на дисплее электровелосипеда

[Велоток](https://welotok.ru/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) · [Поиск по симптомам](https://welotok.ru/remont/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) · [Таблица CSV](diagnostics.csv) · [Подбор деталей](fitment.md)

Один и тот же **21** означает проблему датчика скорости на Bafang DP C18.CAN BUS и нехватку питания на Ride1UP Turris. Сначала найдите маркировку дисплея и модель привода, затем ищите код. Ни одна строка сама по себе не подтверждает необходимость замены детали.

> **Если пропала тяга или машина дёргается**, остановитесь в безопасном месте, выключите привод и исключите случайный запуск. Не повторяйте сбой под нагрузкой, не обходите датчики и не вскрывайте батарею. При отказе тормоза откажитесь от поездки. Повреждённую или вздутую батарею не используйте и не заряжайте. При дыме или шипении отойдите, предупредите окружающих и вызовите экстренную службу из безопасного места. [Памятка Ride1UP](https://support.ride1up.com/support/solutions/articles/65000191022-e-bike-battery-safety-what-every-rider-should-know)

## Как избежать ошибочной расшифровки

1. На стоянке запишите код вместе с буквами, нулями и значками. Сфотографируйте экран целиком.
2. Сравните установленный дисплей, контроллер и версию инструкции. После ремонта они могут отличаться от заводских.
3. Откройте ссылку над таблицей. Если система или редакция отличаются, запросите руководство своей комплектации. Ссылка в правом столбце ведёт к материалу по теме, точную расшифровку даёт руководство.
4. Для мастерской запишите условия появления ошибки, состояние экрана и последние работы. Пример записи — «Turris, 23, вчера снимали заднее колесо, дисплей остался включён».

### Что часто путают

- **E07, 07 и 7.** Для CMACEWHEEL из таблицы ниже E07 указывает на двигатель. У Bafang 07 относится к защите по напряжению. На [схеме S866 V1.0, с. 1](https://m.media-amazon.com/images/I/91SIWkoX22L.pdf#page=1) цифра 7 обозначает позицию значка неисправности двигателя на рисунке. Сама схема не доказывает расшифровку кода E07.
- **MK811 и HK811.** В заголовке руководства CMACEWHEEL указано MK811, в подписи к загрузке — HK811. Поэтому в таблице оставлены только M5 и M8 для перечисленных велосипедов.
- **25.** У Turris это отсечка тяги при торможении, у DP C18.CAN BUS — сигнал крутящего момента. Покупать тормозной датчик только по числу рискованно.

## Если код исчез или экран погас

| Что заметили | Что сообщить мастеру | Разбор |
|---|---|---|
| Экран погас вместе с тягой | Отметьте момент сбоя, уклон и заряд в начале поездки. | [Отключение на подъёме](https://welotok.ru/remont/otklyuchaetsya-na-podeme/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| Экран работает, но мотор дёргается | Укажите, снимали ли колесо и видны ли заломы у оси. | [Сбой тяги](https://welotok.ru/remont/motor-dergaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| Помощь педалям пропала | Запишите режим и тип датчика, если он указан в документации. | [Помощь педалям](https://welotok.ru/remont/ne-rabotaet-pas/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| Педаль провалилась со щелчком | Запишите передачу и факт самопроизвольного переключения. | [Привод цепи](https://welotok.ru/remont/proskakivaet-cep/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| Пробег стал короче | Сравните предыдущие поездки по одному маршруту, температуре и массе груза. | [Расход энергии](https://welotok.ru/remont/bystro-razryazhaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| Зарядка сразу светится зелёным | Сфотографируйте шильдики и запишите показания индикатора самой батареи. | [Индикатор зарядки](https://welotok.ru/remont/zaryadka-gorit-zelenym/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| Скрип или шорох от диска | Укажите, был ли звук при отпущенной ручке и менялись ли колодки. | [Шум тормоза](https://welotok.ru/remont/skripyat-tormoza/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |

## Формат для поиска

В [CSV](diagnostics.csv) пара `system_id` и `code` уникальна. Оба поля текстовые, при импорте отключите преобразование чисел. В `scope_ru` указана область применимости, в `meaning_ru` — краткий смысл сообщения. Сверка источников — 31 декабря 2026 года. Таблицы содержат выборку кодов. Если запрос не дал точного совпадения, оставьте значение неизвестным.

```python
import csv

with open("diagnostics.csv", encoding="utf-8-sig", newline="") as stream:
    errors = {(row["system_id"], row["code"]): row for row in csv.DictReader(stream)}
print(errors["bafang-c18-can", "07"]["meaning_ru"])
assert ("bafang-c18-can", "7") not in errors
```

## CMACEWHEEL GW20, Y20, KS26 · M5, M8

[Таблица от 17 мая 2022 года](https://media.cmacewheel.com/cmacewheel-m5-m8-hk811-manual-for-gw20-y20-ks26/) · `cmace-m5-m8`

| Код | Что сообщает система | Разбор по теме |
|---|---|---|
| `E02` | Сигнал торможения. Уточните, возвращается ли рычаг. | [Тормоза](https://welotok.ru/remont/provalivaetsya-ruchka-tormoza/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `E06` | Напряжение аккумулятора ниже порога. | [Питание](https://welotok.ru/remont/ne-vklyuchaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `E07` | Сбой двигателя. Среди возможных причин указан сигнал датчиков Холла. | [Сравнить коды](https://welotok.ru/remont/oshibka-e07/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `E08` | Неисправность узла на руле. Производитель предлагает проверить его проводку. | [Ручка газа](https://welotok.ru/remont/ne-rabotaet-ruchka-gaza/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `E09` | Сбой блока управления. | [Контроллер](https://welotok.ru/zapchasti/kontroller/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `E10` | Дисплей не получает данные от системы. | [Дисплей](https://welotok.ru/zapchasti/displey/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `E16` | Короткое замыкание в цепи электрозамка. Не включайте систему до осмотра. | [Включение](https://welotok.ru/remont/ne-vklyuchaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |

## Bafang DP C18.CAN BUS

[BF-UM-C-DP C18-EN · ноябрь 2019 · раздел 7.8, с. 14–16](https://www.bafang-e.com/Uploaded/Labels/BF-UM-C-DP%20C18-EN.pdf#page=14) · `bafang-c18-can`

| Код | Что сообщает система | Разбор по теме |
|---|---|---|
| `04` | Ручка газа не вернулась в исходное положение, если установлена. | [Ручка газа](https://welotok.ru/remont/ne-rabotaet-ruchka-gaza/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `05` | Сбой ручки газа, если установлена. | [Ручка газа](https://welotok.ru/remont/ne-rabotaet-ruchka-gaza/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `07` | Сработала защита от повышенного напряжения. | [Сравнить коды](https://welotok.ru/remont/oshibka-e07/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `08` | Нарушен сигнал датчика Холла двигателя. | [Сбой тяги](https://welotok.ru/remont/motor-dergaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `09` | Сбой по фазам двигателя. | [Сбой тяги](https://welotok.ru/remont/motor-dergaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `10` | Двигатель достиг температурного предела защиты. | [Отключение на подъёме](https://welotok.ru/remont/otklyuchaetsya-na-podeme/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `11` | Сбой датчика температуры двигателя. | [Сбой тяги](https://welotok.ru/remont/motor-dergaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `12` | Ошибка измерения тока в контроллере. | [Контроллер](https://welotok.ru/zapchasti/kontroller/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `13` | Сбой термодатчика аккумулятора. | [Питание](https://welotok.ru/remont/ne-vklyuchaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `14` | Контроллер достиг температурного предела защиты. | [Отключение на подъёме](https://welotok.ru/remont/otklyuchaetsya-na-podeme/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `15` | Сбой датчика температуры контроллера. | [Контроллер](https://welotok.ru/zapchasti/kontroller/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `21` | Ошибка датчика скорости. | [Скорость](https://welotok.ru/remont/ne-pokazyvaet-skorost/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `25` | Ошибка сигнала крутящего момента. | [Помощь педалям](https://welotok.ru/remont/ne-rabotaet-pas/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `26` | Сбой канала скорости датчика крутящего момента. | [Помощь педалям](https://welotok.ru/remont/ne-rabotaet-pas/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `27` | Превышение тока контроллера. | [Контроллер](https://welotok.ru/zapchasti/kontroller/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `30` | Нарушение обмена данными. | [Дисплей](https://welotok.ru/zapchasti/displey/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `33` | Ошибочный сигнал тормоза, если установлены датчики. | [Тормоза](https://welotok.ru/remont/provalivaetsya-ruchka-tormoza/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `35` | Сбой в цепи контроля 15 В. | [Контроллер](https://welotok.ru/zapchasti/kontroller/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `36` | Ошибка цепи опроса кнопок. | [Дисплей](https://welotok.ru/zapchasti/displey/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `37` | Сбой цепи сторожевого таймера WDT. | [Контроллер](https://welotok.ru/zapchasti/kontroller/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `41` | Суммарное напряжение батареи слишком высокое. | [Питание](https://welotok.ru/remont/ne-vklyuchaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `42` | Суммарное напряжение батареи слишком низкое. | [Питание](https://welotok.ru/remont/ne-vklyuchaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `43` | Система сообщает о чрезмерной суммарной мощности ячеек. | [Питание](https://welotok.ru/remont/ne-vklyuchaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `44` | Напряжение отдельной ячейки слишком высокое. | [Питание](https://welotok.ru/remont/ne-vklyuchaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `45` | Температура батареи выше допустимой. | [Питание](https://welotok.ru/remont/ne-vklyuchaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `46` | Температура батареи ниже допустимой. | [Питание](https://welotok.ru/remont/ne-vklyuchaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `47` | Система сообщает о чрезмерном уровне заряда. | [Питание](https://welotok.ru/remont/ne-vklyuchaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `48` | Система сообщает о слишком низком уровне заряда. | [Питание](https://welotok.ru/remont/ne-vklyuchaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `61` | Сбой определения переключения, если функция предусмотрена. | [Привод цепи](https://welotok.ru/remont/proskakivaet-cep/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `62` | Электронный переключатель не освобождается, если он установлен. | [Привод цепи](https://welotok.ru/remont/proskakivaet-cep/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `71` | Заедание электронного замка, если установлен. | [Включение](https://welotok.ru/remont/ne-vklyuchaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `81` | Ошибка модуля Bluetooth, если установлен. | [Дисплей](https://welotok.ru/zapchasti/displey/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |

## Ride1UP Turris

[Таблица Turris от 14 января 2026 года](https://support.ride1up.com/support/solutions/articles/65000191032-turris-display-error-codes) · `turris`

| Код | Что сообщает система | Разбор по теме |
|---|---|---|
| `21` | Батарея не обеспечивает нужное питание двигателя и дисплея. Укажите, был ли затяжной подъём. | [Отключение на подъёме](https://welotok.ru/remont/otklyuchaetsya-na-podeme/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `22` | Ошибка ручки газа. | [Ручка газа](https://welotok.ru/remont/ne-rabotaet-ruchka-gaza/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `23` | Ошибка фаз двигателя. Сообщите, снимали ли заднее колесо. | [Сбой тяги](https://welotok.ru/remont/motor-dergaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `24` | Нет обмена с двигателем или нарушен сигнал датчика Холла. | [Сбой тяги](https://welotok.ru/remont/motor-dergaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `25` | Ошибка сигнала отключения тяги тормозом. | [Тормоза](https://welotok.ru/remont/provalivaetsya-ruchka-tormoza/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `26` | Пониженное напряжение питания контроллера от батареи. | [Питание](https://welotok.ru/remont/ne-vklyuchaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `30` | Нарушена связь контроллера с дисплеем. | [Дисплей](https://welotok.ru/zapchasti/displey/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |

## Bosch Intuvia BUI255

[MY2021 · инструкция 1 270 020 XBI · с. 17–18 PDF](https://www.bosch-ebike.com/fileadmin/EBC/Service/Downloads/Bedienungsanleitungen/MY2021/Intuvia/Bosch-eBike-Manual-Intuvia-BUI255-MY21-WEU.pdf#page=17) · `intuvia-255`

| Код | Что сообщает система | Разбор по теме |
|---|---|---|
| `410` | Кнопка на велокомпьютере заблокирована. | [Дисплей](https://welotok.ru/zapchasti/displey/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `414` | Нарушено подключение выносного пульта. | [Дисплей](https://welotok.ru/zapchasti/displey/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `418` | Заблокирована кнопка выносного пульта. | [Дисплей](https://welotok.ru/zapchasti/displey/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `419` | Ошибка конфигурации. | [Дисплей](https://welotok.ru/zapchasti/displey/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `422` | Нарушено подключение блока привода. | [Сбой тяги](https://welotok.ru/remont/motor-dergaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `423` | Ошибка подключения тяговой батареи. | [Питание](https://welotok.ru/remont/ne-vklyuchaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `424` | Компоненты системы не обмениваются данными штатно. | [Дисплей](https://welotok.ru/zapchasti/displey/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `426` | Превышено время ожидания внутри системы. | [Дисплей](https://welotok.ru/zapchasti/displey/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `430` | Разряжен собственный аккумулятор велокомпьютера. | [Включение](https://welotok.ru/remont/ne-vklyuchaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `431` | Ошибка версии программного обеспечения. | [Дисплей](https://welotok.ru/zapchasti/displey/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `440` | Внутренний сбой привода. | [Сбой тяги](https://welotok.ru/remont/motor-dergaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `450` | Внутренний программный сбой. | [Дисплей](https://welotok.ru/zapchasti/displey/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `460` | Ошибка порта USB. | [Дисплей](https://welotok.ru/zapchasti/displey/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `490` | Внутренний сбой велокомпьютера. | [Дисплей](https://welotok.ru/zapchasti/displey/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `500` | Внутренний сбой привода. | [Сбой тяги](https://welotok.ru/remont/motor-dergaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `502` | Ошибка велосипедного освещения. | [Включение](https://welotok.ru/remont/ne-vklyuchaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `503` | Неисправность датчика скорости. | [Скорость](https://welotok.ru/remont/ne-pokazyvaet-skorost/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `504` | Обнаружено искажение сигнала скорости. Помощь ограничена. | [Скорость](https://welotok.ru/remont/ne-pokazyvaet-skorost/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `510` | Сбой внутреннего датчика. | [Сбой тяги](https://welotok.ru/remont/motor-dergaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `511` | Внутренний сбой привода. | [Сбой тяги](https://welotok.ru/remont/motor-dergaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `530` | Ошибка аккумулятора. | [Питание](https://welotok.ru/remont/ne-vklyuchaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `531` | Ошибка конфигурации. | [Дисплей](https://welotok.ru/zapchasti/displey/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `540` | Температура за пределами рабочего диапазона привода. | [Отключение на подъёме](https://welotok.ru/remont/otklyuchaetsya-na-podeme/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `550` | Обнаружена недопустимая нагрузка на систему. | [Включение](https://welotok.ru/remont/ne-vklyuchaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `580` | Ошибка версии программного обеспечения. | [Дисплей](https://welotok.ru/zapchasti/displey/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `591` | Ошибка аутентификации. | [Дисплей](https://welotok.ru/zapchasti/displey/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `592` | Выявлен несовместимый компонент. Проверьте модель дисплея по документам. | [Дисплей](https://welotok.ru/zapchasti/displey/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `593` | Ошибка конфигурации. | [Дисплей](https://welotok.ru/zapchasti/displey/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `595` | Ошибка связи с приводом. | [Дисплей](https://welotok.ru/zapchasti/displey/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `596` | Ошибка связи с приводом. | [Дисплей](https://welotok.ru/zapchasti/displey/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `602` | Внутренний сбой батареи. | [Питание](https://welotok.ru/remont/ne-vklyuchaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `603` | Внутренний сбой батареи. | [Питание](https://welotok.ru/remont/ne-vklyuchaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `605` | Температура батареи за пределами допустимого диапазона. | [Питание](https://welotok.ru/remont/ne-vklyuchaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `606` | Внешняя ошибка батареи. | [Питание](https://welotok.ru/remont/ne-vklyuchaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `610` | Ошибка напряжения батареи. | [Питание](https://welotok.ru/remont/ne-vklyuchaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `620` | Ошибка зарядного устройства. | [Индикатор зарядки](https://welotok.ru/remont/zaryadka-gorit-zelenym/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
| `640` | Внутренний сбой батареи. | [Питание](https://welotok.ru/remont/ne-vklyuchaetsya/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |

## Lectric eBikes · E008

[Только модели из области действия памятки E008](https://help.lectricebikes.com/l/en/article/wrrkrc0cp8-error-code-e-008) · `lectric-e008`

| Код | Что сообщает система | Разбор по теме |
|---|---|---|
| `E008` | Сообщение относится к ручке газа и её подключению. | [Ручка газа](https://welotok.ru/remont/ne-rabotaet-ruchka-gaza/?utm_source=github&utm_medium=referral&utm_campaign=ebike_database&utm_content=diagnostics) |
