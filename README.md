# A Drone Over Kuwait — The World Today, Friday 27 November 2026

[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/c/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Rezzrizz25/makefun-news-image-20261127/rank.svg)](https://make.fun/c/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Rezzrizz25/makefun-news-image-20261127/reward.svg)](https://make.fun/c/news-image-20261127)

Play make.fun bounties with me: https://make.fun/r/v4m1pbv2

![The World Today — Friday, 27 November 2026](entry.png)

A newspaper front page summing up Friday 27 November 2026's world news
in one image: the drone strike over Kuwait leads, with the day's other
big stories from Gaza, the US, Ukraine, Bangkok, Ibiza and the chess
board.

## The day's news

- **Lead — A Drone Over Kuwait.** Kuwait says it intercepted an Iranian
  drone that killed two Italian defence technicians; Iran denies
  responsibility.
- **Gaza ceasefire strains.** Israeli strikes kill 10 Palestinians in
  Gaza, including a Hamas political official and his wife. Hamas weighs
  its response as the fragile truce frays.
- **Storm ruins Thanksgiving.** A massive storm snarls Thanksgiving
  travel: 800,000+ homes without power, 1,000+ flights cancelled or
  delayed, and the 100th Macy's Thanksgiving Day Parade postponed for
  the first time.
- **Zelensky warns the West.** Zelensky tells the BBC the US is too
  focused on the Middle East and questions the "strange" Trump–Putin
  friendship, as Russia hits Kyiv with Zircon hypersonic missiles.
- **Bangkok refinery blaze.** Nine injured, three critically, in a fire
  at a Bangkok oil refinery. Operator Bangchak shuts all units.
- **Tanker capsizes off Ibiza.** A diesel tanker carrying up to 7,000
  tonnes capsizes near Ibiza, killing one crew member.
- **Chess marathon draw.** Gukesh and Sindarov play a marathon draw in
  Game 3 of the World Chess Championship.
- Also today: UK net migration falls to its lowest since 1997; UK train
  knifeman guilty of trying to murder 14; Gérard Depardieu to stand
  trial over alleged 2018 rape; Kim Jong Un vows more nuclear weapons;
  Musk says every US child will get two SpaceX shares; Trump seeks a
  probe into "fake" GDP figures after growth was revised to 4.3%;
  Black Friday sales begin; Ebola in Congo passes 12,000 cases;
  Ramaphosa wins a court bid to overturn an impeachment report.

## How it works

`gen_image.py` draws the front page (1024×1024 PNG) with Pillow at build
time — masthead, headline, a hand-drawn night scene over Kuwait City with
the drone, tracer fire and the Kuwait Towers, six story cards and a footer
ticker of briefs. Re-running `gen_image.py` reproduces the identical PNG.
`main.ts` (Node 22, standard library only, no network) validates the PNG —
signature, 1024×1024 header, every chunk CRC, complete IEND, at most 1 MiB —
then copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default
`/output`) and verifies the copy hashes exactly like the source. Running it
twice produces byte-identical output.
