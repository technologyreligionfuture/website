# Dear 2050 — conference website

Website for "Dear 2050", a one-evening conference organized by students in Prof. David Kittay's Columbia seminar RELI GU4616 "Technology, Religion, Future" (Fall 2026). It is the class's final project.

## Stack and hosting decisions

- Plain static HTML/CSS. No Jekyll, no static site generator, no build step, no frameworks, no npm. GitHub Pages serves the files as-is.
- Single page (`index.html`). Section order: hero (date/time/venue), About the conference, Speakers, Program, Venue, About the class (letter, previous years). The menu reads Speakers · Program · Venue · About and jumps to section anchors; About goes to About the class. Keep sections simple: a heading plus the content.
- Preview locally by opening `index.html` in a browser (or VS Code Live Server). Everything must work from a plain file open: no `fetch()` of local files.
- Repo lives in a GitHub organization (not a personal account) so future cohorts can take it over.
- Domain: NOT decided yet. We don't have access to last year's domain provider. Develop and preview locally for now. Do not create a `CNAME` file until told the domain.
  - Likely plan later: a subdomain of `technologyreligionfuture.xyz` (e.g. `2026.technologyreligionfuture.xyz`). The root domain and `www` are last year's Substack and must not be changed.
- Plain HTML/CSS, minimal JS. No AI-generated images. Any decorative art should be drawn in code (CSS/SVG/canvas).
  - The hero art is a uniform sparse dot grid with the continents as brighter dots, plus film grain, all CSS/SVG: see "Hero" in `assets/css/style.css`. The map dots are `assets/img/world-dots-sparse.svg`, generated from `assets/js/world-dots.js` (Natural Earth land data) by `tools/make-world-dots-sparse.py`; a one-off generator, not a build step. No scripts on the page. `assets/img/world-dots.svg` and `tools/make-world-dots.py` are the older, denser map and are no longer used by the site.

Suggested structure:
```
index.html
assets/css/style.css
assets/img/
```

## Event facts (confirmed)

- Title: Dear 2050 (full title on participant one-pager: "Dear 2050, Sincerely 2026: Explorations in Technology, Religion and Future")
- Tagline (flyer): "To Our Shared Future" / "The future begins with a question"
- Flyer copy: "Join us to explore how technology, religion, and human possibility could shape life in 2050 and the choices we make today."
- Date: Wednesday, December 9, 2026
- Time: 6:30–8:30 pm
- Venue: Tibet House US, 22 W 15th St, New York, NY 10011 (https://thus.org/)
- RSVP: https://luma.com/3d6lbldg
- Instagram: @dear2050.trf
- Contact: trfconference26@gmail.com

## About copy (from the one-pager)

Columbia University students in Professor Kittay's "Technology, Religion, Future" seminar are organizing an evening conference in New York City, convening speakers discussing the intersection of AI × Consciousness × Art & Aesthetics × Policy & Regulation. Format: panel discussions, breakout discussion groups, and informal mingling afterwards.

Purpose: bring the classroom's theoretical debates into the real world, creating a living "time capsule" to commemorate this turning point in human history.

Epigraph: "What happens to a person, or an intelligent species, when they stop telling their own story?" — Shannon Vallor, *The AI Mirror*

Topics from the seminar so far:
- Heidegger's "The Question Concerning Technology"
- The Singularity, and whether it is feasible or even desirable
- Technology: is it sacred or profane? (Eliade)
- Surveillance capitalism (Zuboff) and the technological society (Ellul)
- The Archimedean Point (Arendt) and McLuhan's media theories
- The possibility of living in a simulation and implications for consciousness
- Implications of AI on child development, parenting, and educational regulation

Audience: anyone curious about technology, religion, and the future: students, the general public, lifelong learners.

## Speakers (confirmed so far)

Bios and headshots are NOT in yet (speakers are writing their own; expected ~Dec 1–2). Use placeholders and include a "More speakers to be announced" line.

| Name | Description (internal, rewrite once bios arrive) | Theme |
|---|---|---|
| Bogna Konior | Author, *The Dark Forest Theory of the Internet* | Art & Aesthetics |
| Joe Hollier | Founder, Light Phone | Technology |
| Tjasa Ferme | Executive Artistic Director, Transforma Theatre | Art & Aesthetics |
| Tim McHenry | Curator, Dalai Lama Centre for Tibetan and Indian Ancient Wisdom; project on responsibility to the future | Consciousness |

Pending invites may add more (policy speakers are still being sought).

## Schedule

NOT FINAL. Two drafts conflict (three 20-minute solo talks vs. two panels). Build the schedule section with placeholder entries and a "Full program coming soon" note.

## Time capsule (the class's generative project)

A physical, multimedia time capsule plus a short documentary, both shown at the conference. The class collected drawings and interviews from kids, seniors, and classmates about AI. Attendees will be invited to add to the capsule.

## Last year (archive section)

Last year's site: https://www.technologyreligionfuture.xyz/ (Substack, keep linking to it)
Photos: https://www.flickr.com/photos/204182893@N07/albums/72177720331823361/

Blurb (may be reused):
> On a rainy December night at Tibet House in New York, over 100 people gathered to explore an urgent question: what do AI and emerging technologies mean for our humanity, our communities, and our sense of the sacred?
>
> Four panelists — Scott Snibbe (Buddhist teacher and multimedia artist), Anne-Isabelle de Bokay (AI developer), Anna Jahn (AI policy expert), and Rev. Dr. Ian Rottenberg (chaplain and educator) — brought wisdom from philosophy, tech development, policy, and religious life. The conversation continued in breakout groups and on "Prototopia," a collaborative art installation where participants visualized futures ranging from dystopia to utopia.
>
> Central themes: the gap between human consciousness and AI, the concentration of power in tech development, the role of embodied community in spiritual life, and what we risk losing and might gain as technology reshapes our world.

## Copy sources

All copy may be drawn from relevant places on last year's Substack (https://www.technologyreligionfuture.xyz/ and its posts): about text, descriptions of the seminar, event framing, archive material. Adapt it for this year's event (Dear 2050, Dec 9, 2026) and don't carry over last year's dates or speakers except in the "Last year" section. The facts in this file (date, venue, speakers, RSVP) take priority over anything on the Substack.

## Visual direction

No logo yet. Redesigned Dec 2026 after last year's artwork (dark sky, glowing ring, serif lettering), which the organizers prefer to the printed flyers: near-black blue background, sunset (peach / pink) and faintly rainbow fades, white text with cream-yellow and peach accents, Fraunces headings and DM Sans body. Colors are variables at the top of `assets/css/style.css`. No animations or mouse effects. Keep it readable on phones, since most visitors arrive from the Instagram or the flyer.

## Rules

- NEVER run `git push` (or any command that pushes, force-pushes, or publishes). Only make changes to files in the working tree. Committing locally is fine only if asked. The repo owner reviews and pushes everything herself.
- This repo is public. Never commit passwords, emails other than the contact address above, or internal planning docs.
- Keep content easy to update: clearly marked, commented sections in `index.html`.
