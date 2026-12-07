# Groom Landscape Designs website previews

This repository hosts the public review index and shareable design snapshots. The site files are under `site/`.

## Work locally

From the repository root, run the validation and start the local server. Python 3 is the only dependency.

```sh
python scripts/check_site.py
python -m http.server 4173 --bind 127.0.0.1 --directory site
```

Open [the local review index](http://127.0.0.1:4173/). Use relative URLs for internal links and assets so the pages also work beneath the GitHub Pages repository path.

## Share a review version

1. Work on a branch. Put each reviewable snapshot in its own directory, such as `site/reviews/v01/`, with an `index.html` and its own styles and assets.
2. Leave a shared snapshot unchanged. Create `v02` for the next round, then update the review index to link the new version. Use the HTML `noindex` meta tag on each review page.
3. Include material cleared for public review. Demonstration forms should be labeled and have no submission destination. Keep customer records, credentials and working files outside the repository.
4. Run the local check. The GitHub Actions workflow checks pull requests and deploys `site/` from `main` to GitHub Pages.
5. Verify the hosted URL at phone and desktop sizes after deployment. Record the exact version URL and commit when sharing a round for review.
