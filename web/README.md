# Eggengine web arcade

The arcade is a standalone static site. It adds browser versions of the existing **Hangman** and **Bulls and Cows** games. The originals, their credits and the Python launcher are unchanged. Games that need desktop Python libraries still run from the original checkout.

## Local preview

From the repository root:

```sh
python -m http.server 8000 --bind 127.0.0.1 --directory web
```

Open http://127.0.0.1:8000/. No Python dependencies, Node build, login or configuration are needed to play. Run the game-logic and integration tests with `node --test web/games.test.mjs`.

## Set up Vorrun when you're ready to publish

1. Connect the repository to a static Vercel preview with `web` as the root directory. Use **Other** / no framework, no install/build command, and `.` as the output directory. Check the preview before connecting any domain.
2. When the maintainers approve going live, assign the agreed hostname, intended to be `eggengine.vorrun.com`. Nothing in this repo creates that hostname or publishes the site.
3. In Vorrun, create a project for the actual live URL and add checks for `/` and `/health.json`. The latter is a lightweight **static hosting** check, not a report on whether a game or its JavaScript passed.
4. Optional: register the Boolean control `eggengine_arcade_open` (default `true`) in Vorrun and copy the **public** project key to `web/vorrun.mjs`. The registered site's origin must match the deployed site. The page reads this control once when it loads: a Boolean `false` pauses the browser arcade; a failed request leaves it open. With no public key, it makes no Vorrun requests. It does not collect analytics or send game inputs. Never commit a service-role key or private deployment token.

## Credits

Bulls and Cows is based on Dan's `bulls_and_cows.py`. Hangman is based on the Eggengine project's `Hangman.py`.
