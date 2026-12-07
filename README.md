# anlaco.github.io

The ANLACO website. Static HTML and CSS — no build step, no framework — served by
GitHub Pages at anlaco.com. The only JavaScript is `site.js`: it points the
Solder download button at the installer for the visitor's system and remembers
the language they chose. Without it every page still works.

It presents [Solder](https://github.com/anlaco/solder) (visual programming for
instrumentation and control, with its DAQ add-on) as what you can use today.
[Anvil](https://github.com/anlaco/anvil) (sequencer) and
[Crucible](https://github.com/anlaco/Crucible) (the bench's digital twin) are
shown as **experimental** — a direction, not something we recommend yet — and
vi2ovi, the LabVIEW-to-Solder converter, as in development.

## Two languages, Spanish first

Every page exists in Spanish under `/es/` and in English under `/en/`, as
separate pages so that search engines index both (`hreflang` links tie each
pair together). **Spanish is the original**: a change is written in `/es/`
first and then translated into `/en/`. When the two disagree, Spanish wins.

The root `index.html` only sends the visitor to their language — the one they
chose before, else their browser's, else English — and offers both links
without JavaScript. Both languages use the same section ids, so `/#solder`
lands on the right section in either.

Prose may lag behind in English; facts may not. `tools/check-i18n.sh` compares
each pair of pages and fails if the section ids, the Solder version, the GitHub
links or the status chips differ. Run it before every commit:

```sh
sh tools/check-i18n.sh
```

A new Solder release reaches both languages on its own: `site.js` asks GitHub
for the newest release and updates every link marked `data-asset`. The version
written in the HTML is the fallback; update it in both languages when you can.

## Files

| File | What it is |
|---|---|
| `index.html` | Language chooser: redirects to `/es/` or `/en/`. |
| `es/index.html`, `en/index.html` | The landing page, one per language. |
| `es/primer-ovi.html`, `en/first-ovi.html` | Your first OVI: a Celsius to Fahrenheit converter in Solder. |
| `es/aviso-legal.html`, `en/legal-notice.html` | Legal notice. No personal data on purpose: the site is informational and does not sell anything. Revisit if that changes. |
| `es/privacidad.html`, `en/privacy.html` | Privacy policy. Update it if the site ever adds a form, analytics, embeds or any new third-party request. |
| `quickstart.html` | Old address of the Anvil quick start; forwards to "Your first OVI" in your language. |
| `img/primer-ovi/` | Screenshots of that guide, taken while walking it in Solder 0.15.3. |
| `site.js` | Download button and remembered language. Optional. |
| `style.css` | Design tokens, light and dark, plus every component. |
| `favicon.svg` | The mark: a step signal inside a rounded frame. |
| `img/` | Real screenshots of Solder 0.15.3 running the Oven Controller example from the solder repository, with its blocks moved for the picture by `tools/oven-controller-relayout.py` (positions only: the program is the same). Never drawings or mock-ups: retake them from the app when the UI changes. |
| `tools/check-i18n.sh` | Checks that the two languages agree on the facts. |

Everything about Anvil itself lives under `/anvil/`: **The Anvil Book**, which
is not a file here. It is written in `docs/book/` of the
[anvil](https://github.com/anlaco/anvil) repository, rendered with mdBook and
published from that repository's `gh-pages` branch. This site only links to it.

## Working on it

Serve the directory (pages use absolute paths, so opening the files directly
does not load the stylesheet):

```sh
python3 -m http.server 8000
```

There is nothing to compile and nothing to install.

## Brand notes

- **Palette.** Paper and ink, with an amber accent — the colour of a bench
  instrument's display, and deliberately not the blue-green that every
  test-and-measurement vendor already owns. Both themes are defined as tokens
  at the top of `style.css`; change them there and the whole site follows.
- **Mark.** A step waveform crossing a rounded frame: a measured signal, and a
  state machine, which is what a test device mostly is.
- **Typography.** IBM Plex Sans for text and the wordmark (Bold, uppercase,
  .18em tracking) and IBM Plex Mono for code and version numbers. The fonts
  are self-hosted in `fonts/` (latin subset, SIL OFL 1.1), so no request goes
  to a third party; system stacks remain as fallback while they load.
- **Solder and LabVIEW.** Solder is presented as working *like* LabVIEW, for
  people who already know it — not as a copy of it. LabVIEW and NI-DAQmx are
  NI's trademarks, and every page's footer says we are not affiliated.
- **Voice.** Concrete and unembellished. Claims on this site are checked
  against the repositories; project status is stated as it actually is, not as
  we would like it to be.

## Keeping it honest

The status chips (`chip-live`, `chip-wip`, `chip-plan`) and the status section
make specific claims about each project's maturity. When a milestone lands,
update them here too, in both languages — a website that overstates the state
of the code costs more trust than it buys. Guides listed as "in preparation"
stay listed only while someone is actually writing them.

The same goes for the guides: every command and every output on it was
run against the release it names. A guide that no longer works is worse
than none, because the reader blames themselves first. When Solder's interface
changes, walk the page again.
