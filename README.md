# Sudarshan Dhokale — Engineering portfolio

Personal portfolio for [sudarshandhokale.github.io](https://sudarshandhokale.github.io/). The site uses plain HTML, CSS and JavaScript. No build step, external fonts or package installation is required.

## Preview and publish

1. Open `index.html` in a browser with the `assets` folder next to it. Alternatively, open `Sudarshan_Dhokale_Portfolio_Case_Explorer.html` on its own for an offline preview.
2. Copy the contents of the release ZIP into the root of your existing GitHub Pages checkout. Keep `.nojekyll`, the directory structure and the existing Git history. Do not copy the ZIP itself into the repo.
3. Review the changes with `git status` and `git diff --stat`. Stage the updated site files, including the new WebP portrait and the optional export script, then commit and push to the Pages branch.
4. After deployment, check the homepage and [the maintenance case](https://sudarshandhokale.github.io/#xing-story-maintenance) on mobile and desktop.

## Content and interactions

- The opening profile and the 60-second introduction highlight hands-on engineering, architecture and leadership. Experience updates each September, based on a September 2013 career start.
- Selected work covers XING, YogaEasy and Kumolus. The XING explorer has five cases: audience data, partner events, the customer data platform, AWS migration and AI-assisted maintenance. Each includes a before/after comparison. Use the arrow keys or Home/End on a tab to switch cases.
- The SAFEGO section describes the school transport MVP, including the web dashboard, three mobile apps and GPS pipeline. The applied AI section distinguishes internal XING work from SAFEGO testing and the Wearo prototype.
- The contact section offers email, LinkedIn and GitHub. CVs are available on request.

## Maintenance

Edit the source in `index.html`, `styles.css` and `app.js`. The page uses `assets/sudarshan-dhokale.webp`; the original PNG is retained as the source photo and is not loaded by the page. The icon is `assets/favicon.svg`.

After a change, run `python3 build_standalone.py` from the repository root to regenerate the self-contained HTML. The script uses only the Python standard library. The export embeds the stylesheet, JavaScript, icon and portrait, so it can be shared as one file. Commit the regenerated export along with the sources. The script is not needed to serve the site.
