# Pilot Lab (nouveau dépôt)

Archive complète prête pour un nouveau dépôt GitHub (branche `main`).

## Contenu
- `.github/workflows/build.yml` : compilation APK debug via Capacitor + Gradle (`setup-java@v5`, sans clé de signature).
- `patch.py` : copie `NmeaNetPlugin.java` et `MainActivity.java`, permissions Android, icônes.
- `package.json` et `capacitor.config.json` : configuration Capacitor.
- `index.html`, `icon.png`, `icon_foreground.png` : interface et icônes.
- `NmeaNetPlugin.java` et `MainActivity.java` : plugin NMEA UDP/TCP et activité Android.
