# Elephant Walk – handover

Last updated: 18 December 2026. Read this first; it is enough to take over the project.

## What it is

Elephant Walk is a traditional Northern-style (Chiang Mai) Thai massage service in Singapore. The practitioner (Sankar, certified, trained at ITM Chiang Mai) visits the client's home. There is no fee: after the massage he names a charity and the client donates whatever they like. The goal is charity and practice, not income.

Service rules: full body, 90 or 120 minutes, fully clothed, no oil, strictly non-sexual. The client supplies their own mat or bed, sheet and pillow. Sessions on Saturdays and Sundays, some weekdays after 7 pm, first come first served.

## Live now

| Piece | Where | Notes |
| --- | --- | --- |
| Website | https://elephantwalk.vercel.app | Single `index.html` in this repo, auto-deployed by Vercel from `main` |
| Booking | https://cal.com/elephant-walk | Event types `massage-90`, `massage-120`; every booking needs approval |
| Booking emails | Apps Script project "Elephant Walk booking emails" in the elephantwalk.onme Google account | Copy of the code: `project/email/Code.gs` |
| Facebook | https://www.facebook.com/elephantwalk.sg | Business Page, Massage Service |
| Instagram | https://www.instagram.com/elephantwalk.sg/ | Business account |
| Brand email | elephantwalk.onme@gmail.com | Bookings, contact, Instagram and Cal.com login |
| Product document | https://claude.ai/artifact/8zjSd7DFJbUUZtvHpbEvUm | Fuller detail; snapshot in `project/docs/Product-document.md` |

## How it fits together

1. Client opens the website, ticks the health check, enters name, email, mobile, area and length.
2. Any blocking condition keeps the booking button off. Otherwise "Pick a time on my calendar" opens Cal.com with name, email and notes prefilled (notes carry mobile, area, health answers).
3. Cal.com creates a pending booking and fires the **Booking requested** webhook to the Apps Script web app (URL ends `/exec?key=<secret>`).
4. The script emails the client a branded "request received" email and saves a branded "Confirmed" email to Gmail Drafts, addressed to the client.
5. Sankar approves the booking in Cal.com, then edits and sends the draft. Cal.com's own default emails also go out.
6. Fallback: a "request by email" form on the site opens a mailto to the brand email with the client in cc.

## How to change things

- **Website:** edit `index.html`, commit, push to `main`. Vercel publishes in about a minute. Colours are CSS variables (`--rice`, `--ink`, `--red`…) with a dark set; never hard-code hex in markup.
- **Email wording:** edit the script in Apps Script (signed in as elephantwalk.onme), then Deploy, Manage deployments, edit, New version. Keep `project/email/Code.gs` in step, but never commit the real `SECRET`.
- **Check the emails ran:** Apps Script, Executions. Cal.com's "Ping test" always shows "302 Failed" with Google; that is normal.
- **Social posts:** Meta Business Suite, Planner. Instagram must be posted from the Instagram app until it is connected to the Page.
- **Images:** HTML sources in `project/social/sources/` render the social images at exact sizes (Playwright screenshot).
- **3D prints:** `project/3d-print/scripts/` rebuild the models (Python: shapely, trimesh, manifold3d; OCP for STEP).

## Decisions and why

| Decision | Reason |
| --- | --- |
| Name "Elephant Walk" (over Tamil names such as "Thinnai") | International appeal; an elephant's walk is slow, solid and steady, like the massage |
| Practitioner's name kept in the background | Owner wants the brand to lead |
| No fee; charity named only after the massage | Owner's purpose is charity and self-improvement, not money |
| Client's own mat, sheet and pillow | Hygiene |
| Dropped the "ITM Stage 1" mention; explain Northern style instead | Owner is certified; the style matters more to clients than training level |
| Every message says it is massage | Owner's request: taglines must make the service clear |
| "Slow, solid and steady, at the pressure that feels right for you" (not "heavy") | "Heavy" suggested pressure that is too strong |
| Headline rotates seven audience endings | Speak to office workers, runners, carers, parents, shift workers and stressed people |
| Faint elephant line drawings, not photos | Owner prefers line drawings; they match the logo |
| Dark mode follows the device by default, with a toggle | Owner's request |
| Static single-file site on Vercel free, from the owner's personal GitHub | Free and simple; kept apart from his NUS/work account |
| Cal.com free with "requires confirmation" | Public calendar to manage bookings; owner approves each one |
| Health check blocks 8 conditions; 3 others allowed and passed on in notes | Massage is not advised for the blocking ones; the others need care, not refusal |
| Weekday times before 7 pm only warn, never block | Owner's choice: sometimes possible |
| Mobile defaults to +65 but accepts any country | Most clients are local; visitors still possible |
| Handle elephantwalk.sg on both networks | "elephantwalk" is taken on Instagram |
| Facebook Page created from the owner's personal profile | Facebook requires a personal profile; his name is not shown on the Page |
| Instagram signs in with the brand email | Keeps the brand separate from personal accounts |
| Facebook button is "Learn more" to the booking section | Facebook's "Book now" only links to its own booking partners; Cal.com is not one |
| Launch posts 1 Jan 2027, 9:00, 9:05, 9:10 SGT; Welcome last | Owner wanted a New Year launch; the last post sits on top of the Page |
| Booking emails via Apps Script webhook | Cal.com free plan cannot customise email text |
| Approval email saved as a Gmail draft, not sent | Owner wants to edit and send it himself |
| Webhook protected by `?key=` in the URL | Apps Script cannot read request headers, so Cal.com's signature cannot be checked |
| `project/` excluded from deploys (`.vercelignore`), secrets never committed | The repo is public and Vercel serves the repo root |
| 3D prints in black filament for a Bambu P2S; design A sticker/keychain, 20 mm, keychain hole optional | Only black filament available; small and fast to print in rows of 10 |

## Working with the owner

- He reviews before anything goes public. Ask before publishing, posting, sending or creating accounts.
- He types his own passwords and verification codes; never handle credentials.
- Plain, warm wording; no jargon. He is a product owner, comfortable with structure and tables.
- Use the built-in browser; he signs in himself when asked.

## Open items

1. Confirm with the police licensing office whether home-visit massage for donations needs a licence (most important, before real bookings).
2. Attach the Welcome image and schedule the 9:10 AM Facebook post.
3. Connect Instagram to the Facebook Page (Instagram app: Edit profile, Page, Connect existing Page).
4. Schedule the three launch posts on Instagram for 1 Jan 2027.
5. Choose the charity.
6. Have the health-check list reviewed by a doctor or the massage school.
7. Do one real test booking end to end.
8. Optional: own domain (about US$11/yr) and brand email on it; WhatsApp button; update or retire the old design canvas.

## What is in `project/`

| Folder | Contents |
| --- | --- |
| `brand/logos/` | Horizontal, horizontal white, stacked, icon, round profile picture (PNG) |
| `social/` | Facebook cover 1640×624, three launch posts 1080×1350, profile picture; `sources/` has their HTML |
| `email/` | `Code.gs` (secret removed) and previews of both emails |
| `3d-print/` | Fridge magnets (two-colour and black), sticker and keychain at 40 mm and 20 mm: STL, 3MF plates of 10, STEP; build scripts |
| `docs/` | Snapshot of the product document |
| `archive/design-canvas/` | Early layout and logo options; out of date, kept for reference only |
