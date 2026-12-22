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

## Archived courses

`content/legacy/` holds older courses (Ruby, Java, PHP, Android and others) recovered from the Wayback Machine and rebuilt at their original URLs. `scripts/recover_wayback.py` regenerates them from a directory of saved captures.

## Redirects

`scripts/build_redirects.py` writes `data/redirects.csv` after a Hugo build. It folds the old track subdomains into `www` and sends legacy URLs that were not rebuilt to the closest current page. The file is loaded into a Cloudflare Bulk Redirect list named `learnhowtoprogram_redirects`.

## License

The curriculum in `content/` is GPL-3.0-or-later. See `content/LICENSE-EPICODUS.md` and `content/SOURCE.md`.
