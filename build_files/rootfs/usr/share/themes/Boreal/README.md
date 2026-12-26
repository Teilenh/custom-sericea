# Boreal

Thème GTK 2, 3 et 4 pour ma Fedora Sway Atomic. **Boreal** est clair, **Boreal-dark**
est biensur sombre. Les grandes surfaces graphite et le texte crème repris de ma Waybar
et Kitty. 

## Utilisation

L’installation utilisateur sélectionne Boreal-dark, Raleway Medium 12, les
icônes Arashi et le curseur Adwaita à 24 px.


**Super + Maj + T** lance `boreal-toggle-notify` via Sway.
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
