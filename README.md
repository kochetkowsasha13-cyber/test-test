# Particle Storm ⚡

A tiny neon arcade survival game. One HTML file, zero dependencies — works on desktop and mobile.

Open [`index.html`](index.html) in a browser and play. That's it.

## Controls

| Action | Input |
| --- | --- |
| Move | `WASD` / arrow keys / drag on the screen |
| Fire | auto-aimed — your turret shoots the nearest enemy by itself |
| Pause | `P` / `Esc` |
| Mute | `M` |
| Start / restart | `Space` or the button |

## Downloads (APK / IPA)

The **Release APK & IPA** GitHub Actions workflow builds both when `main` changes:

- **ParticleStorm.apk** — Android, debug-signed and ready to install
- **ParticleStorm-unsigned.ipa** — iOS, unsigned (sign it with AltStore / Sideloadly or your own certificate before installing)

The workflow publishes a GitHub Release with both files under the repo's **Releases** tab.

## What's in the game

- Auto-aiming turret — you dodge, it shoots
- 4 enemy types + a boss every 60 seconds
- Power-ups: `+1 HULL`, shield, rapid fire, twin cannons
- Combo chain multiplier, particles, screen shake, WebAudio sound effects
- Best score saved to `localStorage`

## How it works

- Pure HTML + CSS + JavaScript in one file (`index.html`), drawn with `<canvas>`
- Responsive fullscreen canvas, handles touch, keyboard, and window resizing
- Sound is synthesized with the Web Audio API — no audio files needed

## Tip

Want to play it online? Make the repo public and enable GitHub Pages
(Settings → Pages → Deploy from branch → `main` / root).
