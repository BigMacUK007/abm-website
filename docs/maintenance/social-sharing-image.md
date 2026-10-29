# ABM Prospector social-sharing image fix

## State

Prepared and tested locally. Ben approved committing, pushing and publishing in Slack on 29 October 2026.
Publication is in progress. Live verification is required before completion.

Repository: `BigMacUK007/abm-website`.
Local checkout: `/home/benmacai/worktrees/abm-social-image`.
Source revision: `98d6f806bdfc187dc5b1af2a57c701de4d29370c`.

## Cause and change

The live homepage used `/_astro/default.CZ816Hke_2bosb5.jpg`, inherited from AstroWind.
`src/config.yaml` selected `~/assets/images/default.png` as the site-wide image.

- Added `src/assets/images/abm-prospector-social.png`, a 1200 × 630 PNG.
- Used the existing ABM Prospector logo without recolouring or distortion.
- Changed the default image in `src/config.yaml` and its height to 630.
- Removed the template author's `@arthelokyo` Twitter metadata.
- Preserved page-specific article images and all page content.

## Verification

- `node scripts/check-social-image.mjs`: failed on the template image before the fix; passed after it.
- `npm run build`: passed; 107 public pages built.
- `python3 scripts/check-built-social-images.py`: passed on all 107 public pages. 75 use the branded default; 32 retain page-specific images. The separate CMS shell is excluded.
- Browser check of the production build: homepage has the new absolute image URL, 1200 × 630 metadata and `summary_large_image` card type. The generated JPEG loads at 1200 × 630.
- `npx eslint scripts/check-social-image.mjs`: passed.
- `npx prettier --check scripts/check-social-image.mjs`: passed.
- `git diff --check`: passed.
- `npm run check`: Astro diagnostics passed with 0 errors, 0 warnings and 9 hints. ESLint then failed on seven existing unused-variable errors in three unchanged image-generation scripts. No unrelated fixes were made.

Generated homepage image URL:
`https://abmprospector.co.uk/_astro/abm-prospector-social.BVBh7jlm_m6BRN.jpg`.
This is verified in the local build, not deployed production.

# Parent Brand Review — ABM Prospector sharing image

**Sub-brand:** ABM Prospector (existing partner identity)
**Asset type:** Social-sharing image
**Reviewer:** Parent Brand Guardian
**Verdict:** APPROVED

## What I checked
- Existing partner palette and wordmark integrity
- Aspect ratio, clear space and legibility
- Absence of template branding or added marketing claims
- Layout and social-card dimensions

## What works
- Reuses the site's existing navy, pink and charcoal logo unchanged.
- White background and generous margins keep the full wordmark visible.
- No additional typography, claims, photography or group-brand elements.
- This maintains an existing partner identity. It does not introduce a new T40 sub-brand or change the site's design system.

## What does not work
- No issues within this bounded replacement.

## Required changes before sign-off
1. None for the image. Ben must approve publication separately.

## Final word

The replacement is ready for Ben's review. After approved publication, read back the live metadata and image before marking the production issue resolved. Social networks may retain previously cached previews.
