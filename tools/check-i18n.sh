#!/bin/sh
# Checks that the Spanish pages (the originals) and their English translations
# have not drifted apart in what must never differ: the section ids, the Solder
# version written in the HTML, every download link and the status chips.
# Prose is free to lag; facts are not. Run it before every commit:
#   sh tools/check-i18n.sh
cd "$(dirname "$0")/.." || exit 1
fail=0

pair() {  # $1 = Spanish page, $2 = English page
  for what in ids versions links chips; do
    case $what in
      ids)      pat='id="[^"]*"' ;;
      versions) pat='v[0-9]+\.[0-9]+\.[0-9]+(-[a-z]+)?' ;;
      links)    pat='href="https://github\.com/[^"]*"' ;;
      chips)    pat='class="chip [a-z-]*"' ;;
    esac
    a=$(grep -oE "$pat" "$1" | sort | uniq -c)
    b=$(grep -oE "$pat" "$2" | sort | uniq -c)
    if [ "$a" != "$b" ]; then
      echo "DIFFER ($what): $1 vs $2"
      ta=$(mktemp); tb=$(mktemp)
      echo "$a" > "$ta"; echo "$b" > "$tb"
      diff "$ta" "$tb"; rm -f "$ta" "$tb"
      fail=1
    fi
  done
}

pair es/index.html         en/index.html
pair es/primer-ovi.html    en/first-ovi.html
pair es/aviso-legal.html   en/legal-notice.html
pair es/privacidad.html    en/privacy.html

[ $fail -eq 0 ] && echo "OK: the Spanish and English pages agree on ids, versions, links and status."
exit $fail
