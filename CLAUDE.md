# Масла и расходники

Справочник: что заливать в редукторы, ДВС и системы электромобилей и гибридов, по маркам.
Источник – Google-таблица «МАСЛА и прочее» (1_9k_AFXRx-f_THXFTHODhT9dl8joYclLg4zn3q46ByU), перенос 22.10.2026.

- Astro, одна страница `src/pages/index.astro`, данные – `src/data/brands-2.ts` (типы, общие аналоги, марки Leopard–Zeekr) и `src/data/brands.ts` (AITO–Li Auto, общий список). Модель = строки «узел | чем заливать | объём», группа строки определяется по названию.
- В таблице есть картинки-таблицы из мануалов: их в текстовой выгрузке нет, брать из xlsx-экспорта (xl/media).
- Новые данные добавлять в `brands.ts`, не в разметку. Марки на странице сортируются по алфавиту.
- Выкладка (28.12.2026): `bash scripts/vylozhit.sh` – сборка, папка `masla-rashodniki` в ~/Sites/klientam, push → https://deford-studio.github.io/masla-rashodniki/. Push в main этого репо сайт НЕ обновляет: старый адрес tema-mail только пересылает на новый (`pereezd/`).
- Страница закрыта от поисковиков meta noindex (robots.txt в подпапке Pages не работает).
- Node: `~/.local/node/bin`, сборка `npx astro build`.
- Тире только короткое «–».
- Собранное Claude (не из таблицы) – `src/data/nsk/*.json`, всё с синей рамкой, надписью «Проверить» и ссылкой (28.12.2026). Сырые ответы агентов и бриф – `research/`, конвертер – `python3 scripts/convert.py research src/data/nsk research/drom-counts-2026-10-22.json`.
- Решение владельца 23.10.2026: машины старше 2022 не добавлять (поколение должно выпускаться после 2022), упор на Китай; другие страны можно, но тоже 2022+.
- Решение владельца 28.12.2026: японские и бензиновые (и 48 В) не добавлять вообще.
- Порядок добавления: `research/<файл>.json` по `research/BRIEF.md` (поле quote) → `scripts/check_sources.py <файлы>` (цитата на странице источника; тяжёлые PDF – `scripts/kesh_pdf.py`) → `scripts/convert.py` → сборка.
- Каталог RAVENOL: `scripts/ravenol.py` снимает, `scripts/iz_kataloga.py` делает карточки. Руководство важнее: модель из руководства вписать в HAVE. Круглые 1, 2, 10 л – заглушки, объёмом не показывать.
- Сверка с тяжёлыми PDF: `scripts/kesh_pdf.py` (докачка), потом `scripts/sverka_lokalno.py <папка с PDF> research/<файл>.json 2>/dev/null`.
- Вкладки: `/` справочник, `/rashodniki/` расходники из базы владельца (группы по допуску – `src/data/consumables.ts`), `/u-postavshchika/` что есть у GPI24 (gpi54.ru). Каркас и тема – `src/components/Shell.astro`.
- Поставщик: сопоставление вручную `research/gpi/mapping.json`, снимок наличия `research/gpi/positions-*.json` (Playwright, API сайта `/api/products/search/positions` из гостевой сессии), сборка `python3 scripts/supplier.py research/gpi/mapping.json research/gpi/positions-<дата>.json src/data/supplier.json <дата>`. Только фасовки 1–5 л (решение владельца 23.10.2026).

