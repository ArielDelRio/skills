---
name: setup-pwa
description: "Make a web app installable as a standalone PWA on Android, iOS, and desktop, with its own icon, name, and colors. Use when the user wants an app installable or added to the home screen, or when installing it fails or opens with browser UI."
---

# Setup PWA

Make the current web app **installable**: it installs from the browser, launches from its own icon in a standalone window, and looks native. This is the baseline only. Service workers, offline caching, and push stay out unless the user asks; each is a separate decision with its own trade-offs.

Work with the app's existing stack and branding. Change only what installability needs, and keep what already works.

## 1. Inspect

Find and report each of these before writing anything:

- Where the HTML `<head>` is produced (static `index.html`, framework layout, server template) and where static files are served from.
- Any existing manifest, `<link rel="manifest">`, icons, `apple-touch-icon`, `theme-color`, and `viewport` meta.
- The brand source: a logo file (SVG preferred, otherwise PNG of at least 1024×1024) and the background and accent colors from the design tokens.
- Whether auth middleware, a login redirect, or an SPA fallback can answer requests for the manifest or icon paths.
- The production URL. Browsers allow installation only over HTTPS (or `localhost`).

Done when every item has an answer or is reported missing. Ask the user for a logo only when the repo has none.

## 2. Write

### Manifest

Serve `manifest.webmanifest` from the app root with `Content-Type: application/manifest+json` and link it from every page: `<link rel="manifest" href="/manifest.webmanifest">`.

```json
{
  "id": "/",
  "name": "Full App Name",
  "short_name": "App",
  "start_url": "/",
  "scope": "/",
  "display": "standalone",
  "background_color": "#ffffff",
  "icons": [
    { "src": "/icons/icon-192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "/icons/icon-512.png", "sizes": "512x512", "type": "image/png" },
    { "src": "/icons/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable" }
  ]
}
```

- `id` is the app's identity: once users install, changing it creates a separate app. Always set it.
- Chromium requires `name` or `short_name`, a 192 and a 512 icon, `start_url`, and a standalone-type `display`. `short_name` shows under the home-screen icon, so keep it to about 12 characters.
- Take `background_color` from the design tokens; it paints the launch splash.
- Leave `theme_color` out of the manifest. On Android, Chrome paints an installed app's gesture bar with it, and a manifest has no dark variant, so one fixed color shows a wrong-colored strip in the other theme. Without it, Android themes the bar from the phone's setting. The `theme-color` meta tags below still color the status bar, and Chrome's install criteria do not require `theme_color`.

### Icons

Generate PNGs from the brand source with an image tool already on the machine (`magick`, `rsvg-convert`, `sips`) and commit the outputs. The app gains no dependency.

| File | Size | Notes |
| --- | --- | --- |
| `icon-192.png`, `icon-512.png` | 192, 512 | Transparent background is fine. |
| `icon-maskable-512.png` | 512 | Opaque background filling the square; logo inside the central circle of 80% diameter, since launchers crop to their own shape. |
| `apple-touch-icon.png` | 180 | Opaque background; iOS fills transparency with black. |

Keep the existing favicon; it is a separate asset.

### Head tags

```html
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#ffffff">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="apple-touch-icon" href="/icons/apple-touch-icon.png">
```

If the app has a dark theme, add a second `theme-color` with `media="(prefers-color-scheme: dark)"`.

The page cannot draw under Android's gesture bar in an installed app, so a taller layout or `100lvh` will not color it.

### Native feel

- `viewport-fit=cover` draws under the notch and home indicator. Pad every fixed or edge-anchored bar with `env(safe-area-inset-*)`, for example `padding-bottom: max(0.75rem, env(safe-area-inset-bottom, 0px))`.
- A standalone window has no browser back button or address bar. Every screen needs an in-app way back, and links that leave `scope` open in the browser.
- Deep links inside `scope` must load directly, without depending on in-memory state from a previous page.

### Public files

Browsers fetch the manifest without cookies unless its link has `crossorigin="use-credentials"`, and icons load during install outside the page session. Exempt the manifest and icon paths from login redirects. Make sure an SPA fallback cannot answer them with `index.html`.

## 3. Verify

Done when every check below passes. Report each result, and name any check you could not run.

1. Against the deployed URL (or local preview), `curl -sI` the manifest and every icon. Each returns `200` with its real content type (`application/manifest+json`, `image/png`), not `text/html` or a redirect.
2. Chrome DevTools > **Application** > **Manifest**: no errors or Installability warnings, every icon renders, and the maskable preview keeps the logo inside the safe area.
3. Desktop Chrome or Edge: the install icon appears in the address bar, and the installed app opens in its own window with the right name and icon.
4. Real devices, after the user installs (DevTools Device Mode cannot simulate installation):
   - Android Chrome: menu > Install app.
   - iOS Safari: Share > Add to Home Screen.

   On each, confirm the icon, the name, the launch without browser UI, the status and gesture bar colors in light and dark, clear safe areas, working navigation back, and that sign-in survives a relaunch.

## Out of scope

- Service worker, offline, or caching: add only for a concrete offline use case, and never cache private user data.
- Push notifications: need a service worker, explicit user permission, per-device subscriptions, and a Web Push backend. Plan them as their own feature.
