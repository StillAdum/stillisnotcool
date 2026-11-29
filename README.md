# stillisnotcool

Personal bio site. One page (`index.html`) plus **`config.json`** — all your
settings live in `config.json`, so you never need to touch `index.html`.
Deployed with GitHub Pages at https://still.is-not.cool

## Quick start

Edit `config.json`, commit, refresh the page. That is it.

## Options

| Option | What it does |
| --- | --- |
| `name` | Your display name (also becomes the browser tab title) |
| `handle` | Small line under the name |
| `bio` | Short bio on the home card |
| `aboutTitle`, `about` | The About page (`\n` makes a new line) |
| `avatar` | Your profile picture |
| `background` | Background settings, see below |
| `accent` | Accent color, any CSS color (e.g. `#e8923a`) |
| `socials` | Shown on the Links page: `name`, `url`, `icon` (built-in icon name or `img`), optional `iconUrl` for a custom image |
| `music` | Music player settings, see below |
| `discord` | Discord presence card: `show` and `id` (your Discord user ID) |

## Images and videos: repo file, URL, or data URI

Every asset option (`avatar`, `background.image`, `background.video`,
`socials[].iconUrl`, `music.cover`, `music.audio`) accepts:

- a **file in this repo** — e.g. `"assets/bg.mp4"`. Upload files on GitHub:
  repo page -> *Add file* -> *Upload files*.
- a **remote URL** — e.g. `"https://example.com/clip.mp4"`
- a **data URI** — e.g. `"data:image/png;base64,..."`
- a **`.b64` text file** in the repo (e.g. `"assets/pic.png.b64"`) holding raw
  base64 — useful when you want to commit a big image as plain text.

## Background

```json
"background": { "mode": "static", "image": "assets/background.jpg" }
```

- `"mode": "static"` — image background (what the site uses now)
- `"mode": "animated"` — slow moving gradient, no image needed
- `"mode": "video"` — video background:

```json
"background": {
  "mode": "video",
  "video": "assets/bg.mp4",
  "loop": true,
  "muted": true,
  "image": "assets/background.jpg"
}
```

- `video` can be one path/URL, or a list of them (tried in order as codec
  fallbacks).
- `loop: false` makes the video play once and stop on its last frame.
- Keep `muted: true` — browsers block unmuted video autoplay. If you really
  want sound, unmute and the video will start after the visitor's first tap.
- `image` doubles as the poster/fallback while the video loads (and if the
  video cannot load at all).

## Music

```json
"music": {
  "show": true,
  "autoplay": true,
  "link": "https://open.spotify.com/track/...",
  "audio": "",
  "loop": false,
  "volume": 1,
  "title": "", "artist": "", "cover": ""
}
```

- **Spotify mode** (default): set `link` to any Spotify track / album /
  playlist URL. Title and cover art are fetched automatically if you leave
  them empty.
- **Direct audio mode**: set `audio` to an mp3/ogg/wav file in the repo or a
  URL — it takes priority over `link`. The bottom visualizer then reacts to
  the *real* audio frequencies. `loop` repeats the track, `volume` is 0 to 1.
- `autoplay: true` tries to start the music the moment someone opens the
  site. Browsers refuse to play sound before the visitor interacts with the
  page, so if the browser blocks it, the music starts on the first tap /
  keypress and a small "Tap anywhere to start the music" hint appears.
  `"autoplayHint": false` hides that hint.
- The visualizer runs from the moment the site loads (gentle idle wave) and
  jumps to full bars once music is playing.

## Discord presence

Powered by [Lanyard](https://github.com/Phineas/lanyard). Join
`discord.gg/lanyard` once, then put your Discord user ID in `config.json`.
The card shows your status, custom status and every activity (games, Spotify,
rich presence with elapsed time). Activity text wraps, and the card grows to
fit as much content as your RPC throws at it — the home layout rescales
accordingly.

`status.json` (written by the `presence` Action) records when you went
offline, shown as "Offline · since ...".

## Local preview

Run any static server in this folder, e.g. `python3 -m http.server`, then open
http://localhost:8000. Opening `index.html` straight from disk will not load
`config.json` in most browsers.

## Repo layout

- `index.html` — the whole site (layout, styles, logic)
- `config.json` — your settings
- `assets/` — background and avatar images (extracted from the old
  `index.html` by the `extract-assets` Action), plus anything you upload
- `.github/workflows/presence.yml` — records online/offline to `status.json`
- `.github/workflows/extract-assets.yml` — one-time asset extraction
- `scripts/extract_assets.py` — used by that Action
