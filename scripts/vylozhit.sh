#!/bin/bash
# Сборка и выкладка справочника: https://deford-studio.github.io/masla-rashodniki/ (Артём 28.12.2026: «на клиентскую deford, а не tema-mail»)
# Собранный сайт кладём папкой в ~/Sites/klientam и коммитим только её: в том репо работают другие чаты.
set -euo pipefail
cd "$(dirname "$0")/.."; export PATH="$HOME/.local/node/bin:$PATH"
K="$HOME/Sites/klientam"; P=masla-rashodniki; U="https://deford-studio.github.io/$P/"
npx astro build >/dev/null
n=$(grep -oE '[0-9]+ марок, [0-9]+ моделей' dist/index.html) || { echo "сборка без карточек – не выкладываю"; exit 1; }
! grep -q '—' dist/index.html || { echo "длинное тире на странице"; exit 1; }
mkdir -p "$K/$P"; rsync -a --delete dist/ "$K/$P/"
cd "$K"; git add "$P"
if git diff --cached --quiet -- "$P"; then echo "изменений нет: $n"; exit 0; fi
git commit -qm "Масла и расходники: $n" -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>" -- "$P"
python3 "$HOME/.claude/shablony/zashchita-boy.py" "$K" | tail -4
git push -q
for _ in $(seq 1 12); do curl -s "$U?t=$RANDOM" | grep -q "$n" && { echo "выложено: $n – $U"; exit 0; }; sleep 8; done
echo "отправлено, но на странице ещё старое: $U"; exit 1
