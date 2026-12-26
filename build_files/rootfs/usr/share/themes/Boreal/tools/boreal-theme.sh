#!/usr/bin/bash
set -euo pipefail

SCHEMA="org.gnome.desktop.interface"

current=$(gsettings get "$SCHEMA" color-scheme)

case "${1:-toggle}" in
    light)
        variant="light"
        ;;
    dark)
        variant="dark"
        ;;
    toggle)
        if [[ "$current" == "'prefer-dark'" ]]; then
            variant="light"
        else
            variant="dark"
        fi
        ;;
    status)
        echo "$current"
        exit 0
        ;;
    *)
        echo "Usage: boreal-theme {light|dark|toggle|status}" >&2
        exit 1
        ;;
esac

if [[ "$variant" == "dark" ]]; then
    theme="Boreal-dark"
else
    theme="Boreal"
fi

gsettings set "$SCHEMA" gtk-theme "$theme"
gsettings set "$SCHEMA" color-scheme "prefer-$variant"

if [[ "${2:-}" == "--print-variant" ]]; then
    echo "$variant"
fi
