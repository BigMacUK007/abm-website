# Deploy record

Confirmed: 29 October 2026.
Evidence: rank 2. GitHub's Cloudflare Pages check on `98d6f806bdfc187dc5b1af2a57c701de4d29370c` identifies a successful deployment to project `abm-website`, deployment `8937d9b7-7396-4b66-ac31-4a3fd80d9996`. The production domain serves that revision's template image. Ben approved publishing the social-image replacement in Slack.

Production URL: https://abmprospector.co.uk/
Host: Cloudflare Pages, project `abm-website`, Git-integrated.
Production branch: `master`.
Pre-flight: `node scripts/check-social-image.mjs && npm run build && python3 scripts/check-built-social-images.py`.
Deploy: `git push origin master`. Cloudflare's GitHub integration builds and publishes automatically. Follow the `Cloudflare Pages` check using `gh api repos/BigMacUK007/abm-website/commits/<commit>/check-runs`.
Verify: fetch the production homepage with a fresh query string. Assert that `og:image` contains `abm-prospector-social`, then fetch the image and verify its dimensions and content.
Rollback: restore production deployment `8937d9b7-7396-4b66-ac31-4a3fd80d9996` in Cloudflare Pages. Alternatively revert the release commit with `git revert <commit>` and push `master`. Never force-push.

Known pre-existing quality issue: `npm run check` reaches ESLint and fails on seven unused-variable errors in three unchanged image-generation scripts. The Astro build, Astro diagnostics and targeted social-image checks pass.
