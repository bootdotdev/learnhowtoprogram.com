# learnhowtoprogram.com

The rebuild of [learnhowtoprogram.com](https://www.learnhowtoprogram.com), the free programming curriculum originally written by Epicodus and now maintained by Boot.dev.

## Building the site

The site is plain Hugo with no other build step. `site/content/_content.gotmpl` generates every course and lesson page from the layout YAML and markdown in `content/`.

```sh
cd site
hugo server
```

Search needs one more step after a build: `npx pagefind --site public`.

Pushes to `main` deploy to Cloudflare Pages through `.github/workflows/deploy.yml`. Pull requests from this repository get a preview deployment.

After a build, check that every live URL still exists:

```sh
python3 scripts/check_parity.py
```

## Regenerating the URL map

The script needs local clones of the deployed `epicodus/lhtp-*` GitHub Pages repos in one directory.

```sh
python3 scripts/build_url_map.py path/to/built-sites
```

## License

The curriculum in `content/` is GPL-3.0-or-later. See `content/LICENSE-EPICODUS.md` and `content/SOURCE.md`.
