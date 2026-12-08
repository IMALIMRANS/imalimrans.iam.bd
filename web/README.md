# MD Sayed Islam website (mdsayedislam.com)

Plain HTML, CSS and JavaScript. No framework, no build step needed to host it.

## Upload
Upload everything in this folder to the root of the hosting (the folder that serves mdsayedislam.com).
Each page lives in its own folder: about/index.html, education/index.html, and so on.

## Before launch (3 quick things)
1. Add the profile photo as assets/img/profile.jpg (square, about 800x800), then run `python3 tools/build.py` or add this line inside `<div class="avatar">` in index.html: <img src="assets/img/profile.jpg" alt="Portrait of MD Sayed Islam" width="400" height="400">
2. Put the public contact email in assets/js/config.js so the contact form works.
3. Submit https://mdsayedislam.com/sitemap.xml in Google Search Console and Bing Webmaster Tools.

## Add or change information
- Easy way: edit the DATA section at the top of tools/build.py, then run `python3 tools/build.py`. It rewrites every page, the CV, sitemap, llms.txt and data/profile.json together.
- Manual way: edit the HTML files directly.

## What helps search and AI tools
Schema.org JSON-LD (Person, WebSite, FAQPage, Breadcrumbs) on every page, canonical URLs, Open Graph cards, sitemap.xml, robots.txt that allows search and AI crawlers, llms.txt, llms-full.txt, data/profile.json and the CV as plain text (cv/md-sayed-islam-cv.md).
