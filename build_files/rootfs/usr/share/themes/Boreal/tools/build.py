#!/usr/bin/env python3
"""Rebuild both installable Boreal themes from the canonical palette and styles."""

import json
from pathlib import Path
from string import Template


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "src"
PALETTES = json.loads((SOURCE / "palette.json").read_text())
WIDGETS = (SOURCE / "widgets.css").read_text()

GTK_COLORS = {
    "theme_fg_color": "text",
    "theme_bg_color": "canvas",
    "theme_text_color": "text",
    "theme_base_color": "view",
    "theme_selected_bg_color": "selection",
    "theme_selected_fg_color": "on_selection",
    "theme_unfocused_fg_color": "muted",
    "theme_unfocused_text_color": "text",
    "theme_unfocused_bg_color": "canvas",
    "theme_unfocused_base_color": "view",
    "theme_unfocused_selected_bg_color": "selection",
    "theme_unfocused_selected_fg_color": "on_selection",
    "insensitive_bg_color": "panel",
    "insensitive_fg_color": "disabled",
    "insensitive_base_color": "view",
    "borders": "border",
    "unfocused_borders": "border",
    "content_view_bg": "view",
    "text_view_bg": "view",
    "link_color": "link",
    "warning_color": "orange",
    "error_color": "red",
    "success_color": "green",
}

ADW_COLORS = {
    "accent_bg_color": "accent",
    "accent_fg_color": "on_accent",
    "accent_color": "accent",
    "destructive_bg_color": "red",
    "destructive_fg_color": "on_accent",
    "destructive_color": "red",
    "error_bg_color": "red",
    "error_fg_color": "on_accent",
    "error_color": "red",
    "warning_bg_color": "warning_surface",
    "warning_fg_color": "orange",
    "warning_color": "orange",
    "success_bg_color": "green",
    "success_fg_color": "on_accent",
    "success_color": "green",
    "window_bg_color": "canvas",
    "window_fg_color": "text",
    "view_bg_color": "view",
    "view_fg_color": "text",
    "headerbar_bg_color": "panel",
    "headerbar_backdrop_color": "panel",
    "headerbar_fg_color": "text",
    "headerbar_border_color": "border",
    "sidebar_bg_color": "inset",
    "sidebar_backdrop_color": "inset",
    "sidebar_fg_color": "text",
    "secondary_sidebar_bg_color": "raised",
    "secondary_sidebar_backdrop_color": "panel",
    "secondary_sidebar_fg_color": "text",
    "card_bg_color": "raised",
    "card_fg_color": "text",
    "dialog_bg_color": "raised",
    "dialog_fg_color": "text",
    "popover_bg_color": "raised",
    "popover_fg_color": "text",
}

ADW_DETAILS = {
    "boreal-detail-color": "yellow",
    "boreal-inset-bg-color": "inset",
    "boreal-hover-bg-color": "hover",
    "boreal-divider-color": "divider",
    "boreal-scroll-thumb-color": "scroll_thumb",
    "boreal-selection-bg-color": "selection",
    "boreal-selection-fg-color": "on_selection",
    "boreal-sidebar-marker-color": "accent_hover",
    "boreal-link-color": "link",
    "boreal-visited-link-color": "visited_link",
    "boreal-icon-hover-color": "icon_hover",
}

GTK4_WIDGETS = """
entry:focus-within:not(:backdrop), spinbutton:focus-within:not(:backdrop) {
  border-color: @boreal_accent;
  box-shadow: inset 0 0 0 1px @boreal_accent;
}

listview:not(:focus-within) > row:selected, listview > row:selected:focus-within,
columnview row:selected:focus-within, gridview child:selected:focus-within {
  color: @boreal_on_selection;
  background-color: @boreal_selection;
}
"""


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def stylesheet(toolkit, variant):
    palette = PALETTES[variant]
    if toolkit == 3:
        suffix = "-dark" if variant == "dark" else ""
        resource = f"Adwaita/gtk-contained{suffix}.css"
    else:
        resource = f"Default/Default-{variant}.css"
    chunks = [
        "/* Generated from src/; edit the sources and run tools/build.py. */",
        f'@import url("resource:///org/gtk/libgtk/theme/{resource}");',
        "",
    ]
    chunks.extend(f"@define-color boreal_{key} {value};" for key, value in palette.items())
    chunks.extend(
        f"@define-color {key} {palette[value]};" for key, value in GTK_COLORS.items()
    )
    chunks.extend(["", WIDGETS])
    if toolkit == 3:
        chunks.append((SOURCE / "gtk3.css").read_text())
    else:
        chunks.extend(
            f"@define-color {key} {palette[value]};" for key, value in ADW_COLORS.items()
        )
        chunks.append(GTK4_WIDGETS)
    return "\n".join(chunks)


def adwaita_stylesheet():
    chunks = ["/* Boreal palette and component refinements for Libadwaita 1.10+. */"]
    for variant, palette in PALETTES.items():
        chunks.extend([f"@media (prefers-color-scheme: {variant}) {{", "  :root {"])
        chunks.extend(
            f"    --{key.replace('_', '-')}: {palette[value]};"
            for key, value in ADW_COLORS.items()
        )
        chunks.extend(f"    --{key}: {palette[value]};" for key, value in ADW_DETAILS.items())
        chunks.extend(["  }", "}", ""])
    chunks.append((SOURCE / "libadwaita.css").read_text())
    return "\n".join(chunks)


def build():
    for variant, directory in [("light", ROOT), ("dark", ROOT.with_name("Boreal-dark"))]:
        name = directory.name
        write(
            directory / "index.theme",
            f"[Desktop Entry]\nType=X-GNOME-Metatheme\nName={name}\n"
            f"Comment=Boreal GTK theme ({variant})\n\n"
            f"[X-GNOME-Metatheme]\nGtkTheme={name}\nIconTheme=Arashi\n"
            "CursorTheme=Adwaita\nCursorSize=24\n",
        )
        rc = Template((SOURCE / "gtk2.rc").read_text()).substitute(PALETTES[variant])
        write(directory / "gtk-2.0/gtkrc", rc)
        for toolkit in (3, 4):
            css_directory = directory / f"gtk-{toolkit}.0"
            write(css_directory / "gtk.css", stylesheet(toolkit, variant))
            write(css_directory / "gtk-dark.css", stylesheet(toolkit, "dark"))
    write(ROOT / "libadwaita/gtk.css", adwaita_stylesheet())


if __name__ == "__main__":
    build()
