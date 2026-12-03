A two-button switch between the light and dark themes. Every artifact page carries one, so a reader can pick a theme whatever their system setting.

## Usage
- Put it at the top right of the first band, on the title row, under the brand rule. It stays there on phones: it is about 180px wide.
- Light is the primary theme and dark is derived. The toggle sets `data-theme` on `<html>`, which `tokens.css` already reads, so the page needs no other theme code.
- The pressed button marks the theme in use, with a `chip` fill and an `ink` edge. The other shows `ink-2` text on `paper`. Labels are "Light" and "Dark", with the `light_mode` and `dark_mode` icons at 20px.
- The script remembers the choice for this viewer in `localStorage` under `mn-theme`, inside `try` blocks, so a page with storage blocked still works. The claude.ai viewer can still set its own theme on the page; the toggle then shows that theme.
- Put the script at the top of the page, before the `<style>`, so a saved dark choice applies before the first paint.
- Typed artifacts, such as Slides decks and this Design System page, draw their own frame and take no toggle.
- The consumer provides the markup and the script, once per page:

```html
<div class="mn-theme" role="group" aria-label="Theme">
  <button type="button" data-set-theme="light" aria-pressed="false"><svg class="mn-icon" viewBox="0 -960 960 960" aria-hidden="true"><path d="M575.15-384.85q39.46-39.46 39.46-95.15 0-55.69-39.46-95.15-39.46-39.46-95.15-39.46-55.69 0-95.15 39.46-39.46 39.46-39.46 95.15 0 55.69 39.46 95.15 39.46 39.46 95.15 39.46 55.69 0 95.15-39.46Zm-222.61 32.31Q300-405.08 300-480q0-74.92 52.54-127.46Q405.08-660 480-660q74.92 0 127.46 52.54Q660-554.92 660-480q0 74.92-52.54 127.46Q554.92-300 480-300q-74.92 0-127.46-52.54ZM200-457.31H50v-45.38h150v45.38Zm710 0H760v-45.38h150v45.38ZM457.31-760v-150h45.38v150h-45.38Zm0 710v-150h45.38v150h-45.38ZM267.39-662.62l-93.08-90.46 32.23-33.61L296.77-694l-29.38 31.38Zm486.69 488.7-91.46-92.7L693.61-298l92.08 91.08-31.61 33ZM662-693.61l91.08-92.08 33.61 31.61-92.08 91.46L662-693.61ZM173.92-206.54 266-298l31.23 31.23-90.69 92.85-32.62-32.62ZM480-480Z"/></svg>Light</button>
  <button type="button" data-set-theme="dark" aria-pressed="false"><svg class="mn-icon" viewBox="0 -960 960 960" aria-hidden="true"><path d="M481.15-140q-141.66 0-240.83-99.17-99.16-99.16-99.16-240.83 0-135.77 92.11-232.88 92.11-97.12 225.57-105.2 4.16 0 9.12.31 4.96.31 13.96.49-27.15 30.9-41.96 71.74-14.81 40.85-14.81 85.54 0 98.33 68.84 167.17Q562.82-424 661.15-424q44.31 0 85.35-13.69 41.04-13.69 71.5-38.61.23 7.38.54 11.23.3 3.84.3 7.38-7.69 133.46-104.8 225.57Q616.92-140 481.15-140Zm0-45.39q103.23 0 181.35-62.49 78.11-62.5 101.19-149.66-23.46 9.46-49.82 14.19-26.36 4.74-52.72 4.74-116.92 0-199.15-82.23T379.77-660q0-23.23 4.42-48.62 4.42-25.38 15.5-56.15-92.61 28.16-152.88 107.47-60.27 79.31-60.27 177.3 0 122.77 85.92 208.69t208.69 85.92Zm-5.53-289.69Z"/></svg>Dark</button>
</div>

<script>
{
  const root = document.documentElement, KEY = 'mn-theme', dark = matchMedia('(prefers-color-scheme: dark)');
  try { const t = localStorage.getItem(KEY); if (t === 'light' || t === 'dark') root.dataset.theme = t; } catch (e) {}
  const theme = () => root.dataset.theme === 'dark' || (root.dataset.theme !== 'light' && dark.matches) ? 'dark' : 'light';
  const paint = () => document.querySelectorAll('[data-set-theme]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.setTheme === theme())));
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-set-theme]');
    if (!b) return;
    root.dataset.theme = b.dataset.setTheme;
    try { localStorage.setItem(KEY, b.dataset.setTheme); } catch (e) {}
  });
  new MutationObserver(paint).observe(root, {attributes: true, attributeFilter: ['data-theme']});
  dark.addEventListener('change', paint);
  document.addEventListener('DOMContentLoaded', paint);
  paint();
}
</script>
```
