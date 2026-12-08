#!/bin/zsh
# Baixa imagens do Pinterest (links i.pinimg.com) numa pasta e monta a folha de contato.
# Uso: baixar_pinterest.sh <pasta-destino> <url1> <url2> ...
# Dica: troque /236x/ ou /736x/ por /originals/ no link para pegar a maior resolução.
destino=$1; shift; mkdir -p "$destino"; i=1
for u in "$@"; do
  u=${u/\/236x\//\/originals\/}; u=${u/\/736x\//\/originals\/}
  curl -s -L -A "Mozilla/5.0" -o "$destino/$(printf %02d $i).jpg" "$u"
  i=$((i+1))
done
python3 "$(dirname "$0")/folha_contato.py" "$destino" "$destino/_folha.jpg"
