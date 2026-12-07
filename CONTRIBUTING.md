# Contributing — Add Your Tool (Free)

Thanks for submitting! One merged pull request lists your tool in **both** places:

1. This repo's README (discovery — GitHub marks those links nofollow, that's GitHub's policy)
2. The project website on GitHub Pages — **with a standard dofollow link**

## Rules (read first — PRs that break these are closed)

- The tool must be **live and working** at the URL you submit. No landing pages, waitlists or "coming soon".
- **One tool per PR.** One entry in `_data/tools.json` only.
- No affiliate, referral, shortened or tracking links. Direct tool URL only.
- Description: **12–25 words**, factual, no hype words ("best", "#1", "revolutionary"), no keyword stuffing.
- Correct category + honest pricing label: `Free`, `Freemium` or `Paid`.
- No duplicate of an already-listed tool, no adult / gambling / spam tools.
- You must be the tool's owner or team member, or have their permission.

## How to submit (3 minutes)

1. Fork this repo.
2. Open `_data/tools.json` and add ONE entry at the end of your category group:

```json
{
  "name": "My Tool Name",
  "url": "https://mytool.example.com/",
  "description": "One factual sentence of 12-25 words describing exactly what the tool does for its users.",
  "category": "Image Tools",
  "pricing": "Free",
  "featured": false
}
```

Valid categories: `Network Tools`, `TikTok Tools`, `Image Tools`, `SEO Tools`, `Finance Tools`, `Developer Tools`, `Hindi Tools`, `Exam Tools` (new category? Say so in the PR).

3. Keep the JSON valid (trailing commas break it — check with any JSON validator).
4. Open the PR using the PR template. Title: `Add: <Tool Name>`.
5. Review normally takes 2–7 days. If accepted and merged, the README and the website update automatically.

## Don't use GitHub?

Open a **"Submit a tool" issue** instead (template provided) with the same details. A maintainer will add the entry if it fits.

## Featured listings

`featured: true` is **not** set by submitters. Featured spots (⭐) are editorial / paid placements arranged via UtilzyHub's List Your Tool page — never add it in a PR.

## Removal / updates

Wrong pricing, dead link or outdated description? Open a PR or issue and it will be fixed. Tools that go offline are removed on the next review.
