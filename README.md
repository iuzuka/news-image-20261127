[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/iuzuka/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/iuzuka/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# The World in One Page — Friday 27 November 2026

One image summing up the world's news of Friday 27 November 2026, as a
newspaper front page: `main.ts` copies `entry.png` to `/output/entry.png`.

## The day's news (researched 27 Nov 2026)

- **Lead — The Gulf:** a day after a drone attack in Kuwait killed two
  Italian technicians, the crisis widened. Iran's Revolutionary Guards
  said naval mines struck tankers in the Strait of Hormuz, two tankers
  exploding and burning off Oman. Houthi missiles hit Saudi ports and
  Riyadh; a strike on the Jazan refinery killed one worker. Tehran
  denies any role in Kuwait.
- **United States:** heavy rain and flooding battered both coasts on
  Thanksgiving. Macy's 100th parade was postponed and flights were
  disrupted into Friday.
- **Trade:** Washington proposed new tariffs on imports from 14
  partners — China, the EU, Japan and India among them. Beijing
  threatened retaliation.
- **Egypt:** a petrol tanker crashed and caught fire on a highway near
  Cairo, killing at least 31 people.
- **Indonesia:** at least 13 people died and more were trapped when
  floodwater swamped an unauthorised gold mine.
- **Also:** Spain votes Sunday as Vox eyes power; UK net migration
  falls to its lowest since 1997; Bangladesh garment workers clash
  with police over pay; China tests a floating bridge of boats off
  Taiwan; Gukesh–Sindarov draw Game 3 of the World Chess Championship
  in 60 moves (1½–1½); Kim seeks wider deployment of tactical nukes.

Sources: Reuters, AP, CNN, The Wall Street Journal. Every dated claim
above was checked against reporting published on 27 November 2026; the
Kuwait drone attack itself happened on Thursday 26 November and is
framed here as the previous day's news, as the lead says.

## How it was built

`draw_news27.py` (PIL, standard library + Pillow) draws a flat-design
front page with programmatic typesetting — no AI-generated text. The
illustrations are stylised drawings, not photographs. Rebuild with
`python3 draw_news27.py`; it writes a 1024x1024 PNG under 1 MiB.

## Referral

https://make.fun/r/9p6337rb
