# Technical SEO audit checklist for small websites (free)

A 30-minute self-check you can run before paying anyone for SEO. These are the technical basics only: no content strategy, no backlinks.
Tools: Google Search Console (free), your browser, and optionally a free crawler such as Screaming Frog (free up to 500 URLs).

## 1. Can Google find and index your pages?
- [ ] Search Console → *Pages*: how many pages are "Indexed" vs "Not indexed"? Open each "Why pages aren't indexed" reason.
- [ ] `yoursite.com/robots.txt` does not contain `Disallow: /` for all user agents (a common leftover from staging sites).
- [ ] Key pages have no `<meta name="robots" content="noindex">` (View source → search "noindex").
- [ ] An XML sitemap exists (often `/sitemap.xml`), is submitted in Search Console and lists only live, indexable URLs.
- [ ] Canonical tags point to the page itself (or to the correct main version), not to the homepage or a staging domain.

## 2. One version of every URL
- [ ] `http://` redirects to `https://`, and `www` / non-`www` redirect to a single version (one hop, 301).
- [ ] No redirect chains (A → B → C) on important pages.
- [ ] No mixed content: HTTPS pages don't load images or scripts over `http://`.

## 3. Broken things
- [ ] No internal links to 404 pages (a crawler lists them).
- [ ] Deleted products and pages redirect to the closest relevant page, not all to the homepage.
- [ ] Custom 404 page with navigation back to the site.

## 4. On-page basics (every important page)
- [ ] Unique `<title>` of roughly 50–60 characters containing the page's main topic.
- [ ] Unique meta description of roughly 140–160 characters, written for humans.
- [ ] Exactly one `<h1>`, and headings in a logical order.
- [ ] Images have descriptive `alt` text and are compressed (WebP/AVIF where possible).
- [ ] No duplicate pages competing for the same query (e.g. `/product?color=red` copies without canonicals).

## 5. Mobile and speed
- [ ] The page is usable on a phone: no horizontal scrolling, tap targets aren't cramped, text is readable.
- [ ] PageSpeed Insights: note the Core Web Vitals (LCP, INP, CLS) for the homepage and one key template page.
- [ ] No huge hero images or video autoplay slowing the first screen.

## 6. Structure
- [ ] Every important page is reachable within about 3 clicks from the homepage.
- [ ] Orphan pages (no internal links pointing to them) are linked or removed.
- [ ] Structured data, if used, validates in Google's Rich Results Test.

## Turning findings into a fix list
Write each issue as: **page/template → problem → fix → priority (now / soon / later)**.
Fix indexing blockers first, then broken links and redirects, then titles and metas, then speed.

---
Free resource by **Kestrel Desk** (one person; AI-assisted work with a written QA checklist). Want this done for your site,
with a prioritised fix list? Technical SEO audit on Kwork, from $10:
https://kwork.com/audit/55735109/i-will-do-a-technical-seo-audit-of-your-website-with-a-fix-list
No ranking promises: an audit tells you what's broken and how to fix it.
