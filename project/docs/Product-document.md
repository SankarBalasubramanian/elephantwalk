# Elephant Walk – Product document

Dec 18, 2026 · @Sankar Balasubramanian

## Overview

Elephant Walk is a traditional Northern-style Thai massage service, given at the client’s home in Singapore, with no fee. After the massage the practitioner names a charity, and the client donates whatever they like.

The practitioner is certified (trained at ITM, Chiang Mai). The aim is to help a charity and to keep improving as a practitioner, not to earn money. The practitioner’s own name stays in the background; the brand leads.

| Item | Status |
| --- | --- |
| Website | Live at [elephantwalk.vercel.app](https://elephantwalk.vercel.app) |
| Booking calendar | Live at [cal.com/elephant-walk](https://cal.com/elephant-walk) |
| Facebook Page | Live at [facebook.com/elephantwalk.sg](https://www.facebook.com/elephantwalk.sg) |
| Instagram | Live at [instagram.com/elephantwalk.sg](https://www.instagram.com/elephantwalk.sg/), not yet connected to the Facebook Page |
| Launch posts | 3 Facebook posts scheduled for 1 January 2027 |
| Licensing | Not yet confirmed with the authorities |

## Service

Each session is a full-body Northern-style Thai massage of 90 or 120 minutes at the client’s home, strictly non-sexual.

| Attribute | Detail |
| --- | --- |
| Style | Northern (Chiang Mai) Thai massage: slow stretches, palm and thumb pressure along the energy lines, steady compressions |
| Pressure | Slow, solid and steady, at the pressure that feels right for the client |
| Dress | Fully clothed, no oil |
| Length | 90 or 120 minutes |
| Location | The client’s home, anywhere in Singapore |
| Hygiene | The practitioner brings no mat, sheet or pillow; the client uses their own mat or bed, sheet and pillow |
| Availability | Saturdays and Sundays, 9 am to 9 pm; some weekdays from 7 pm to 10 pm; first come, first served |
| Price | No fee; the client donates any amount to a charity named after the massage |

## Brand and identity

The brand is Elephant Walk: a massage given the way an elephant walks, slow, solid and steady. The name was chosen for international appeal.

**Taglines.** The website headline keeps “Thai massage for” fixed and rotates seven endings every 3.5 seconds, each for a different audience:

1. the shoulders that carried your whole week (everyone)
2. the neck that spent all day bent over a screen (office workers)
3. the legs that ran the extra mile (runners and gym-goers)
4. the hands that care for everyone else (nurses and carers)
5. the parents who never get a break (parents)
6. the mind that won’t switch off (stress, poor sleep)
7. the back that worked the long shift (shift workers)

**Visual identity.**

| Element | Light mode | Dark mode |
| --- | --- | --- |
| Background | Rice #FAFAF7 | Warm charcoal #151413 |
| Text | Ink #161616 | Off-white #ECEAE3 |
| Accent | Lacquer red #9E2B25 | Brighter red #E06A5F |
| Accent, dark | #701C18 | #F29A90 |
| Soft accent | Pale pink #F0C2BE | Pale pink #F0C2BE |

- **Fonts:** Instrument Serif for headings (with “Walk” in italic), Manrope for body text.
- **Logo:** a single-line drawing of a walking elephant on a ground line, in lacquer red. Versions: horizontal, horizontal white, stacked, icon, and a round red profile picture.
- **Drawings:** faint elephant line art in the same style sits behind the website’s hero, the Northern-style section (a small procession) and the charity section (mother and calf).
- **Voice:** plain, calm and warm; always says it is massage; never mentions money beyond “no fee”.

## Customer journey and booking

A client books on the website in about two minutes. Booking only unlocks once the health check is done and nothing that rules out massage is ticked.

*Diagram: Only a clear health check unlocks booking (booking journey · 8 steps, 1 decision)*

The calendar button opens Cal.com in a new tab with the name, email and notes already filled in. Clients who prefer email can send a request with two preferred times instead; it goes to elephantwalk.onme@gmail.com with a copy to the client.

**Health check.** The client ticks any that apply, or “None of these apply to me”.

| Condition | Effect |
| --- | --- |
| Pregnant | Blocks booking |
| Surgery, a fracture or a serious injury in the last 3 months | Blocks booking |
| Fever, flu or a contagious illness right now | Blocks booking |
| History of blood clots or deep vein thrombosis | Blocks booking |
| Uncontrolled high blood pressure or a heart condition | Blocks booking |
| Osteoporosis or brittle bones | Blocks booking |
| Currently having cancer treatment | Blocks booking |
| Open wounds, burns or a skin infection | Blocks booking |
| A slipped disc, or back or neck problems | Allowed, passed on in the booking notes |
| Taking blood-thinning medicine | Allowed, passed on in the booking notes |
| Diabetes | Allowed, passed on in the booking notes |

**Form fields.** Name, email, mobile (defaults to +65, any country allowed), area in Singapore and session length are required; notes are optional.

**Calendar settings (Cal.com).**

| Setting | Value |
| --- | --- |
| Event types | Thai massage – 90 min (`massage-90`), Thai massage – 120 min (`massage-120`) |
| Location | Client’s address |
| Confirmation | Every booking needs the practitioner’s approval; pending bookings still hold the slot |
| Buffer | 30 minutes after each session |
| Hours | Sat and Sun 9 am–9 pm; Mon–Fri 7–10 pm |
| Time zone | Asia/Singapore |
| Calendar | Synced with the elephantwalk.onme Google Calendar |

**Booking emails.** A Google Apps Script in the elephantwalk.onme Gmail receives Cal.com’s Booking Requested webhook, because Cal.com’s free plan does not allow custom email text.

| Email | Sent | Subject |
| --- | --- | --- |
| Request received | Automatically to the client, within seconds of booking | We’ve received your Thai massage request for {date} |
| Booking confirmed | Saved to Gmail Drafts, addressed to the client; edited and sent by the practitioner after confirming in Cal.com | Confirmed: your Thai massage on {date} |

Cal.com’s own default emails are still sent as well. Status: live since 18 December 2026. The script is the Apps Script project “Elephant Walk booking emails” in the elephantwalk.onme Google account; its run log is under Executions. Google always answers Cal.com’s ping test with “302 Failed”; the run log is the real check.

## Website

The website is a single page at [elephantwalk.vercel.app](https://elephantwalk.vercel.app), hosted free on Vercel. It redeploys automatically from the GitHub repository on every push to `main`.

| Item | Detail |
| --- | --- |
| Address | [elephantwalk.vercel.app](https://elephantwalk.vercel.app) |
| Repository | [SankarBalasubramanian/elephantwalk](https://github.com/SankarBalasubramanian/elephantwalk), branch `main`, personal GitHub account |
| Hosting | Vercel free plan, auto-deploy from GitHub |
| Files | `index.html` (the whole site), `favicon.svg`, `apple-touch-icon.png`, `og-image.png` (1200 × 630 link preview) |
| Contact email | elephantwalk.onme@gmail.com |
| Domain | None yet; a .com costs about US$11 a year |

**Page sections**, in order:

1. Header: logo, links to 01 Session, 02 Charity, 03 Book, and a light/dark toggle.
2. Hero: rotating headline, short intro, Book a session button.
3. 01 The session: length, own items for hygiene, the elephant walk, at home in Singapore.
4. Northern-style Thai massage: what the style is.
5. 02 Give what you like: Book, Unwind, Give, and the no-fee note.
6. 03 Request a time: health check, contact form, calendar button, email fallback.
7. Footer: brand line, Instagram, Facebook and email links.

**Features.**

- Dark mode follows the device setting by default; the header toggle overrides it and is remembered per device.
- Each section ends with a Back to top link; scrolling is smooth.
- The rotating headline respects reduced-motion settings and pauses when the tab is hidden.
- Link previews on WhatsApp, Facebook and others show the brand image.

**To change the site:** edit `index.html` in the repository and push to `main`. Vercel publishes it within about a minute.

## Social media

Both accounts use the handle elephantwalk.sg. Three Facebook launch posts are scheduled for New Year’s Day 2027; Instagram is live but not yet connected to the Facebook Page.

| Channel | Facebook Page | Instagram |
| --- | --- | --- |
| Address | [facebook.com/elephantwalk.sg](https://www.facebook.com/elephantwalk.sg) | [instagram.com/elephantwalk.sg](https://www.instagram.com/elephantwalk.sg/) |
| Name | Elephant Walk - Thai Massage at Home | Elephant Walk · Thai Massage |
| Type | Business Page, category Massage Service | Business account, category Massage Service |
| Owner login | Created from Sankar’s personal Facebook profile | Signs in with elephantwalk.onme@gmail.com |
| Images | Logo profile picture and brand cover photo | Logo profile picture |
| Link | Website, plus a Learn more button to the booking section | Website link in bio |
| Location | Singapore; no hours shown | Singapore |

**Bios.**

- Facebook: “Traditional Northern-style Thai massage at your home in Singapore. Slow, solid and steady, at the pressure that feels right for you. No fee - give what you like to charity.”
- Instagram: “Traditional Thai massage · at your home 🇸🇬 / Slow, solid and steady 🐘 / No fee — give what you like to charity / Book ↓”

**Scheduled launch posts (Facebook, 1 January 2027, Singapore time).** The Welcome post goes out last so it sits at the top of the Page.

| Time | Post | Image file | Status |
| --- | --- | --- | --- |
| 9:00 AM | What is Northern-style Thai massage? | Elephant-Walk-post-3-northern-style.png | Scheduled |
| 9:05 AM | How it works: Book, Unwind, Give | Elephant-Walk-post-2-how-it-works.png | Scheduled |
| 9:10 AM | Welcome: Thai massage for the shoulders that carried your whole week | Elephant-Walk-post-1-welcome.png | Image and Schedule click pending |

The same three posts still need scheduling in the Instagram app (Share, More options, Schedule this post), in the same order.

## Accounts and assets

Elephant Walk runs on six free accounts. Passwords are kept by Sankar and are not recorded here.

| Account | Address | Signs in with | Used for |
| --- | --- | --- | --- |
| Gmail | elephantwalk.onme@gmail.com | Brand email | Bookings, contact, Instagram login |
| Cal.com | [cal.com/elephant-walk](https://cal.com/elephant-walk) | Brand email | Booking calendar, linked to the brand Google Calendar |
| GitHub | [SankarBalasubramanian/elephantwalk](https://github.com/SankarBalasubramanian/elephantwalk) | Personal GitHub account | Website source |
| Vercel | [elephantwalk.vercel.app](https://elephantwalk.vercel.app) | Personal GitHub account | Website hosting |
| Facebook | [facebook.com/elephantwalk.sg](https://www.facebook.com/elephantwalk.sg) | Personal Facebook profile | Page, Meta Business Suite, scheduled posts |
| Instagram | [@elephantwalk.sg](https://www.instagram.com/elephantwalk.sg/) | Brand email | Instagram business account |

**Design files.**

| Asset | Files |
| --- | --- |
| Logos | Horizontal, horizontal white, stacked, icon, round profile picture (PNG, plus a zip of all) |
| Social images | Facebook cover (1640 × 624), three launch posts (1080 × 1350), profile picture (1080 × 1080) |
| Website images | Link preview image (1200 × 630), favicon, phone home-screen icon |
| 3D prints | Fridge magnets (round 50 mm and an 80 × 28 mm nameplate), stickers and keychains at 40 mm and 20 mm, for a Bambu P2S in black filament; STL, 3MF and STEP |
| Design canvas | Earlier layout options and logo concepts; no longer matches the live site |

## Open items

The most important open item is confirming with the authorities whether home-visit massage for donations needs a licence, before taking bookings.

- [ ] Confirm licensing for home-visit massage in Singapore with the police licensing office
- [ ] Attach the Welcome image and schedule the 9:10 AM Facebook post
- [ ] Connect Instagram to the Facebook Page (Instagram app: Edit profile, Page, Connect existing Page)
- [ ] Schedule the three launch posts on Instagram for 1 January 2027
- [ ] Decide which charity to name after sessions
- [ ] Review the health-check list with a trusted source (doctor or massage school)
- [ ] Optional: buy a domain (about US$11 a year) and set up a free brand email on it
- [ ] Optional: add a WhatsApp button once a business number is chosen
- [ ] Optional: update the design canvas to match the live site

## Change log

All changes are live; nothing is waiting to be published. Website entries match the repository history (Singapore time).

| Date | Area | Change |
| --- | --- | --- |
| 18 Dec 2026 | Facebook | Two launch posts scheduled for 1 January 2027, 9:00 and 9:05 AM |
| 18 Dec 2026 | Website | Footer links to Instagram and Facebook added |
| 18 Dec 2026 | Instagram | @elephantwalk.sg created and switched to a business account; bio, picture and website link set |
| 18 Dec 2026 | Facebook | Page created with logo, cover, bio, contact details, Learn more button and username elephantwalk.sg |
| 18 Dec 2026 | Website | Dark mode added, following the device setting with a header toggle |
| 18 Dec 2026 | Website | Faint elephant line drawings added behind three sections |
| 18 Dec 2026 | Website | Intro reworded: slow, solid and steady, at the pressure that feels right |
| 18 Dec 2026 | Website | Hero headline rotates through seven audience lines |
| 18 Dec 2026 | Website | Booking email changed to elephantwalk.onme@gmail.com |
| 18 Dec 2026 | Website | Booking moved to the Cal.com calendar; icons and link preview image added |
| 18 Dec 2026 | Website | Health check and form validation added |
| 6 Dec 2026 | Website | First version published on Vercel |
