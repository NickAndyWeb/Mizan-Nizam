#!/usr/bin/env bash
# Installs the "Arabic (Mizan Nizam)" keyboard layout on Ubuntu (GNOME, Wayland or X11).
#
#   bash installa-mizan-nizam.sh               install or update
#   bash installa-mizan-nizam.sh --uninstall   remove
#
# Keep this script next to the file "mizan_nizam". Run it as your normal user:
# it asks for the administrator password only to change the system files.
set -euo pipefail

NAME=mizan_nizam
DIR="$(cd "$(dirname "$0")" && pwd)"
XKB="${XKB_ROOT:-/usr/share/X11/xkb}"
MODE=install
case "${1:-}" in
  '') ;;
  --uninstall) MODE=uninstall ;;
  *) echo "Usage: bash $(basename "$0") [--uninstall]" >&2; exit 2 ;;
esac

if [ "$(id -u)" -eq 0 ] && [ -n "${SUDO_USER:-}" ]; then
  echo "Run this script without sudo: it asks for the password by itself." >&2
  exit 1
fi
if [ "$MODE" = install ] && [ ! -f "$DIR/$NAME" ]; then
  echo "File '$NAME' not found next to this script." >&2
  exit 1
fi

if [ "$MODE" = install ]; then
  echo "1/3  Copying the layout to $XKB/symbols/$NAME"
  sudo install -m 644 "$DIR/$NAME" "$XKB/symbols/$NAME"
else
  echo "1/3  Removing $XKB/symbols/$NAME"
  sudo rm -f "$XKB/symbols/$NAME"
fi

echo "2/3  Updating the system list of layouts (first backup: .bak-mizan)"
for f in "$XKB/rules/evdev.xml" "$XKB/rules/base.xml"; do
  [ -e "$f" ] || continue
  real="$(readlink -f "$f")"
  [ -e "$real.bak-mizan" ] || sudo cp "$real" "$real.bak-mizan"
  sudo python3 - "$real" "$MODE" <<'PY'
import re, sys
import xml.etree.ElementTree as ET
path, mode = sys.argv[1:]
old = open(path, encoding='utf-8').read()
# drops an entry left by an earlier installation (inside one <layout> block only)
text = re.sub(r'\s*<layout>\s*<configItem[^>]*>\s*<name>mizan_nizam</name>.*?</layout>', '', old, flags=re.S)
if mode == 'install':
    entry = """
    <layout>
      <configItem>
        <name>mizan_nizam</name>
        <shortDescription>ar</shortDescription>
        <description>Arabic (Mizan Nizam)</description>
        <languageList>
          <iso639Id>ara</iso639Id>
        </languageList>
      </configItem>
    </layout>
  """
    i = text.rfind('</layoutList>')
    if i < 0:
        sys.exit('layoutList not found in ' + path)
    text = text[:i].rstrip() + entry + text[i:]
ET.fromstring(text.encode('utf-8'))          # never write a broken list
if text != old:
    open(path, 'w', encoding='utf-8').write(text)
PY
  echo "     $real"
done

echo "3/3  Updating your input sources"
if command -v gsettings >/dev/null 2>&1 && cur="$(gsettings get org.gnome.desktop.input-sources sources 2>/dev/null)"; then
  new="$(python3 - "$cur" "$MODE" <<'PY'
import ast, sys
sources = ast.literal_eval(sys.argv[1].replace('@a(ss) ', ''))
me = ('xkb', 'mizan_nizam')
if sys.argv[2] == 'uninstall':
    sources = [s for s in sources if s != me]
elif me not in sources:
    sources.append(me)
print(sources if sources else '@a(ss) []')
PY
)"
  gsettings set org.gnome.desktop.input-sources sources "$new"
  echo "     now: $new"
else
  echo "     GNOME settings not found: add or remove the layout in your desktop's keyboard settings."
fi

echo
if [ "$MODE" = install ]; then
  echo "Done. Log out and log in again, then press Super+Space and choose \"Arabic (Mizan Nizam)\"."
  echo "After an update of the xkb-data package, run this script again."
else
  echo "Done. Log out and log in again."
fi
