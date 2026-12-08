# Pre-launch website QA checklist + bug report template (free)

Run this on a staging copy first, then repeat the starred (★) items on the live site straight after launch.

## Devices to test (minimum)
- Desktop Chrome, desktop Safari or Firefox
- iPhone Safari (real device if possible), Android Chrome
- One narrow viewport (360 px) and one wide one (1440 px+)

## Functional
- [ ] ★ Every form submits, shows a confirmation, and the message actually arrives (check the inbox/CRM).
- [ ] Form validation: empty, too long, wrong e-mail format, special characters (`O'Brien`, `Šarūnas`, emoji).
- [ ] ★ Checkout / signup / booking flow works end to end with a test payment or test account.
- [ ] Login, logout, password reset e-mail.
- [ ] Search returns sensible results, and "no results" is handled.
- [ ] ★ Analytics and pixels fire once per event, not twice.

## Content and links
- [ ] ★ No broken internal links or images (a crawler or link checker helps).
- [ ] No placeholder text ("Lorem ipsum", "TODO", "test product").
- [ ] Spelling on the homepage, pricing page, checkout and e-mails.
- [ ] Legal pages linked: privacy policy, terms, cookie policy where required.
- [ ] Favicon, page titles and social share preview (Open Graph image).

## Layout
- [ ] No horizontal scrolling on mobile; menus open and close.
- [ ] Sticky headers or chat widgets don't cover buttons.
- [ ] Long words and translated text don't break buttons.

## Technical
- [ ] ★ HTTPS everywhere, no mixed-content warnings in the browser console.
- [ ] ★ Old URLs redirect (301) to their new equivalents.
- [ ] Staging `noindex` / password protection removed on live.
- [ ] Custom 404 page.
- [ ] The cookie banner actually blocks non-essential cookies until the visitor consents (where the law requires it).

## Bug report template
```
Title:     [Where] [what goes wrong] — e.g. "Checkout: Pay button does nothing on iPhone"
Steps:     1) ... 2) ... 3) ...
Expected:  what should happen
Actual:    what happens instead
Env:       device, OS, browser + version, logged in/out
Evidence:  screenshot / screen recording / console error text
Severity:  blocker / major / minor / cosmetic
```
One bug per report. Developers fix what they can reproduce.

---
Free resource by **Kestrel Desk**. Want someone to run this on your site and send a clear bug report?
Website bug testing on Kwork, from $10: https://kwork.com/testing/55735222/i-will-test-your-website-for-bugs-and-send-a-clear-bug-report
