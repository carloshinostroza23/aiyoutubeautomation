# Skills de la Academia AI YouTube Automation

Skills para Claude Code (terminal o app de escritorio): `radiografia-empaque-yt`, `guion-puente-logico` y `edicion-capcut`.
Se instalan una sola vez y se actualizan solas.

## Instalación (una sola vez)

### Opción A · Comandos

Abre una terminal (PowerShell en Windows, Terminal en Mac) y pega:

```
claude plugin marketplace add carloshinostroza23/aiyoutubeautomation
claude plugin install aiyoutubeautomation@aiyoutubeautomation
```

Luego activa la actualización automática: abre Claude Code, escribe `/plugin`, entra en **Marketplaces**, elige **aiyoutubeautomation** y activa **auto-update**.

### Opción B · Pegar en la configuración

Abre el archivo `settings.json` de Claude Code (Windows: `C:\Users\TU_NOMBRE\.claude\settings.json`; Mac: `~/.claude/settings.json`) y añade dentro de las llaves principales:

```json
"extraKnownMarketplaces": {
  "aiyoutubeautomation": {
    "source": { "source": "github", "repo": "carloshinostroza23/aiyoutubeautomation" },
    "autoUpdate": true
  }
},
"enabledPlugins": {
  "aiyoutubeautomation@aiyoutubeautomation": true
}
```

## Uso

Las skills se llaman con el prefijo `aiyoutubeautomation:`, por ejemplo `/aiyoutubeautomation:guion-puente-logico`. También se activan solas al pedir «hazme el guion», «radiografía de empaque», «edita mi proyecto de CapCut»…

Si antes instalaste estas skills con un zip, borra esas carpetas de `.claude/skills` para no tenerlas duplicadas.

## Actualizaciones

Llegan solas: Claude Code revisa si hay versión nueva al empezar cada sesión. Para cargarla al momento, escribe `/reload-plugins` o abre una sesión nueva.
