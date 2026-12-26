# Boreal

Thème GTK 2, 3 et 4 pour ma Fedora Sway Atomic. **Boreal** est clair, **Boreal-dark**
est biensur sombre. Les grandes surfaces graphite et le texte crème repris de ma Waybar
et Kitty. 

## Utilisation

L’installation utilisateur sélectionne Boreal-dark, Raleway Medium 12, les
icônes Arashi et le curseur Adwaita à 24 px.

```sh
~/.local/bin/boreal-theme light
~/.local/bin/boreal-theme dark
~/.local/bin/boreal-theme toggle
~/.local/bin/boreal-theme font raleway
~/.local/bin/boreal-theme font lilex
~/.local/bin/boreal-theme adwaita native
~/.local/bin/boreal-theme adwaita boreal
~/.local/bin/boreal-theme status
~/.local/bin/boreal-theme restore
```

**Super + Maj + T** lance `tools/boreal-toggle-notify` via Sway.
Ce script appelle `boreal-theme` et affiche **Boreal — Clair** ou **Boreal —
Sombre** après une bascule réussie. La notification utilise `notify-send`
(`libnotify`) et le serveur de notifications de la session ; `boreal-theme
toggle` reste utilisable seul.


### Nemo

la barre latérale est réglée à 215 px. Les icônes de navigation
de `xapp-symbolic-icons` sont installées dans `~/.local/share/icons/hicolor` ;
les dossiers gardent leurs icônes Arashi. Le panneau des emplacements de Nemo
dessine ses sélections cellule par cellule ; le trait bleu est réservé aux
panneaux qui permettent de l’afficher une fois par ligne, comme les raccourcis
de Thunar et les panneaux Libadwaita.

## Structure et reconstruction

Les deux dossiers prêts à l’emploi sont `~/.themes/Boreal` et
`~/.themes/Boreal-dark`. Pour déplacer l’installation utilisateur complète,
copier les deux dossiers côte à côte dans `~/.themes/`, puis lancer
`~/.themes/Boreal/tools/boreal-theme install`
L’activation crée les réglages GTK et les liens de découverte des thèmes.

Les polices et les thèmes d’icônes et de curseur s’installent séparément.

- `src/palette.json` : couleurs des deux variantes.
- `src/widgets.css` : composants GTK 3 et 4, chargés au-dessus des styles et
  ressources intégrés aux bibliothèques GTK.
- `src/gtk3.css` : raccord des widgets propres à Nemo avec les styles communs.
- `src/libadwaita.css` : détails propres au mode Libadwaita personnalisé.
- `src/gtk2.rc` : styles GTK 2, sans moteur tiers.
- `libadwaita/gtk.css` : palette facultative côté utilisateur.
- `tools/` : reconstruction, activation et bascule avec notification Sway.
- `gtk-2.0/`, `gtk-3.0/`, `gtk-4.0/` : fichiers directement utilisables.


