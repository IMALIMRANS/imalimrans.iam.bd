# MD Sayed Islam website (mdsayedislam.com)

Plain HTML, CSS and JavaScript. No framework, no build step needed to host it.

## Upload
Upload everything in this folder to the root of the hosting (the folder that serves mdsayedislam.com).
Each page lives in its own folder: about/index.html, education/index.html, and so on.

## Before launch (3 quick things)
1. Add the client's photos to assets/img/client/ using the exact file names in assets/img/client/README.txt (profile.jpg first). Empty spots show a neat 'Photo coming soon' box and fill in automatically when the file appears. Add ?slots to a page address to see each empty box's file name.
2. Put the public contact email in assets/js/config.js so the contact form works.
3. Submit https://mdsayedislam.com/sitemap.xml in Google Search Console and Bing Webmaster Tools.

## Add or change information
- Easy way: edit the DATA section at the top of tools/build.py, then run `python3 tools/build.py`. It rewrites every page, the CV, sitemap, llms.txt and data/profile.json together.
- Manual way: edit the HTML files directly.

## What helps search and AI tools
Schema.org JSON-LD (Person, WebSite, FAQPage, Breadcrumbs) on every page, canonical URLs, Open Graph cards, sitemap.xml, robots.txt that allows search and AI crawlers, llms.txt, llms-full.txt, data/profile.json and the CV as plain text (cv/md-sayed-islam-cv.md).

## Photos
All photos live in assets/img/ (owner's photos) and assets/img/client/ (client's photos). Pictures are never cropped: the full photo always shows, with a soft blur of the same photo filling spare space.
To use a different picture, replace the file with the same name, or change the IMGS list in tools/build.py.

## Design (v3 "Policy Dossier")
- Frosted-glass cards over a soft moving colour backdrop, light and dark themes.
- The home page has a 3D glass scene that follows the mouse (or a finger). Cards tilt in 3D on hover.
- Colours, glass strength and spacing are variables at the top of assets/css/style.css.
- Empty photo spots now show a clean gradient card instead of a "coming soon" box. The photo gallery on the Activities page hides itself until you add run-1.jpg ... run-6.jpg.
- Running `python3 tools/build.py` no longer erases the email you put in assets/js/config.js.

## Files added in the latest update
- assets/css/ui.css and assets/js/ui.js: the glass side menu, profile card and "My story" read-more, now shared by every page (before, only the home page had them).
- assets/img/travel-sajek-01..13.jpg: Sajek photos (edit the list in tools/build.py > TRAVEL to reorder).

## Latest update: where each image lives
- assets/img/DUCSU.png and assets/img/event-*.jpg: Beyond academics posters. assets/img/course-*.jpg: course posters. assets/img/learning-global-affairs.jpg: Learning hero.
- assets/img/place-*.jpg: place pictures cut from the places collage. assets/img/travel-sajek-*.jpg: Sajek photos.
- assets/img/projects-icon.png: put your Projects icon here (used on the home page At a glance card). Until it exists a built-in vector icon is shown.
- assets/img/client/: profile.jpg, education-*.jpg, project-*.jpg. Replace a file with the same name to change a picture.

## Design (v4)
Styles live in one file: assets/css/site.css. The home hero uses assets/img/client/profile.jpg as a full-width photo (a blurred copy fills the background, the sharp photo sits on the right and fades into it). Replace that file to change the hero picture.

## Projects page
Project images: assets/img/project-bft-banner.jpg, project-bft-poster.jpg, project-islamicbrief-logo.jpg. Edit the PCARDS list in tools/build.py to change text, details or add the IslamicBrief link (url).
