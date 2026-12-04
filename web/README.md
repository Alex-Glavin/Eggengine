# Eggengine web arcade

The arcade is a standalone static site with the seven distinct Eggengine games playable in-browser: Hangman, Bulls & Cows, Blob Gamble, Maze, PixelQuest, Dogfight, and PlaneClash. The browser ports adapt the original mechanics and preserve creator credits. Egg Chase is an eighth, original bonus cartridge inspired by classic maze-chase games. The original Python files and launcher are unchanged.

Use the numbered cartridge list or the cabinet arrows (keyboard left/right also work) to choose a game, then press Play. The larger games load on demand only while selected; Full page opens the original browser port on its own. The separate desktop chat utility is not a game and is not included.
## Local preview

From the repository root:

```sh
python -m http.server 8000 --bind 127.0.0.1 --directory web
```

Open http://127.0.0.1:8000/. No Python dependencies, Node build, login or configuration are needed to play. Run the game-logic and integration tests with `node --test web/games.test.mjs web/eggchase.test.mjs`.

## Set up Vorrun when you're ready to publish

1. Connect the repository to a static Vercel preview with `web` as the root directory. Use **Other** / no framework, no install/build command, and `.` as the output directory. Check the preview before connecting any domain.
2. When the maintainers approve going live, assign the agreed hostname, intended to be `eggengine.vorrun.com`. Nothing in this repo creates that hostname or publishes the site.
3. In Vorrun, create a project for the actual live URL and add checks for `/` and `/health.json`. The latter is a lightweight **static hosting** check, not a report on whether a game or its JavaScript passed.
4. Optional: register the Boolean control `eggengine_arcade_open` (default `true`) in Vorrun and copy the **public** project key to `web/vorrun.mjs`. The registered site's origin must match the deployed site. The page reads this control once when it loads: a Boolean `false` pauses the browser arcade; a failed request leaves it open. With no public key, it makes no Vorrun requests. It does not collect analytics or send game inputs. Never commit a service-role key or private deployment token.

## Credits

Bulls and Cows is based on Dan's `bulls_and_cows.py`. Hangman is based on the Eggengine project's `Hangman.py`.
