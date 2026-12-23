# rbengine.github.io

The website of the RB packages for Roblox games: <https://rbengine.github.io/>. It explains in words what each package
does. The code and the API pages are in the repository of each package.

The site is plain HTML and CSS, with no build step. GitHub Pages serves the folder `docs/`.

## See it on your computer

```sh
python -m http.server 8000 --directory docs
```

Then open <http://localhost:8000/>. Opening a file directly does not work, because each page loads the shared header,
navigation and footer from the server.

## Check it

```sh
python tests/check_site.py
```

[`AGENTS.md`](AGENTS.md) has the structure and the rules.
