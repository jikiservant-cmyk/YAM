# Youth Aflame Ministries (YAM) website

Static website for Youth Aflame Ministries, Uganda (linked to Flames Church).

## Run it

```bash
node server.js          # http://localhost:3000  (set PORT to change)
```

No install step is needed to view it. Any static host works.

## Rebuild

```bash
python3 tools/build.py
```

Copy lives in `tools/content.py`; shared layout and navigation are in `tools/layout.py`; page assembly is in `tools/build.py`. Styles are in `assets/css/site.css` and behaviour in `assets/js/site.js`.
