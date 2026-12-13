# Two observations, one timestamp

[English](../README.md) · [Русский](../README.ru.md)

Two virtual observations start at UTC second 1000. Both prices rise by one unit. Why does only one observation record a WIN?

| Synthetic instrument | Side | Entry | Expiry | Exit | Outcome |
|---|---|---|---|---|---|
| PAIR-A | UP | 100 | 1060 | 101 | WIN |
| PAIR-B | DOWN | 200 | 1120 | 201 | LOSS |

[The Python example](../demo/observation.py) keeps a separate object per observation. A quote must match both market and pair. At second 1060, PAIR-B is still pending. A missing quote cannot establish a result. After the five-second grace period in this example, a timeout check can mark the observation UNRESOLVED. A later quote cannot rewrite the result.

The [architecture diagram](../README.md#inside-the-private-r420-prototype) summarizes the private code reviewed for R4.20. The Mini App checks the owner at the API boundary. The R4.20 layer extends the previous application with Academy content. The diagram groups version layers by responsibility and omits strategy internals. The reference model tests settlement only. Its timing policy illustrates the concept and does not specify production parameters.

<a id="ru"></a>

## Два наблюдения с одинаковым временем входа

В примере выше оба наблюдения начинаются на секунде 1000 по UTC. Обе цены растут на единицу. Для PAIR-A задано направление вверх, для PAIR-B — вниз. Поэтому результаты различаются.

[Модель на Python](../demo/observation.py) хранит состояние каждого наблюдения отдельно. Котировка должна совпадать по рынку и паре. На секунде 1060 второе наблюдение ещё открыто. Если подходящей котировки нет, после пяти секунд ожидания проверка тайм-аута может зафиксировать UNRESOLVED. Поздняя котировка уже не изменит итог.

[Схема](../README.ru.md#архитектура-закрытого-прототипа-r420) обобщает изученный код R4.20. API проверяет владельца, а слой R4.20 расширяет предыдущую версию приложения материалами Академии. На схеме компоненты сгруппированы по назначению. Учебный пример проверяет только определение исхода. Пять секунд — параметр примера. Закрытые правила стратегий в него не входят.
