# Integrated Build

[Open the projects-first portfolio](https://timothyson39-wq.github.io/portfolio/list.html) · [Portfolio repository](https://github.com/timothyson39-wq/portfolio) · [Keyboard, phone and link checks](#browser-checks)

## Why I chose the list

An internship reviewer should be able to see a project, understand my role and inspect the code before reading my background. The [card layout](https://timothyson39-wq.github.io/portfolio/) opens with my introduction and About section. The list keeps the introduction, puts Projects first in the navigation and moves About below the work. On a simulated phone, that moved the project section up by 573 pixels.

The first two links in Magic Hand give readers different ways to explore the project. “Magic Hand case study” explains my decisions. “Play as guest” opens the demo. The description tells readers that private score history requires the local Flask build, so they know what to expect before they play.

## What I contributed

**[Magic Hand](https://timothyson39-wq.github.io/magic-hand/portfolio/)** — I designed the controls and playtested the gestures. Drawing a precise shape while dodging was difficult, so I separated preparing a spell from casting it. A player can now draw a rune when there’s room and save it for the next wave. I used Codex to implement changes and write checks. Playtesting caught a problem the enemy-count test missed. The count was right, but enemies arrived one at a time. The [wave test](https://github.com/timothyson39-wq/magic-hand/blob/7c8f4c4eec5ff579771a03bf10b35b5ccebb1fc9/review/waves.test.mjs) documents the schedule. [Try the guest arena](https://timothyson39-wq.github.io/magic-hand/portfolio/arena/) or [inspect the source](https://github.com/timothyson39-wq/magic-hand/tree/7c8f4c4eec5ff579771a03bf10b35b5ccebb1fc9).

**[OOP Calculator](https://timothyson39-wq.github.io/portfolio/projects/oop-calculator.html)** — I used Git and GitHub to manage revisions and automated checks on this AI-assisted Python project. The case study follows an arithmetic command from the prompt to a calculation object and then to history. It links to the [source](https://github.com/timothyson39-wq/my-oop-calculator) and test runs.

**Group Customer Studio · Unfinished** — I still need to verify my individual work against the team repository before describing my contribution. The group case study is pending.

## Browser checks

Codex ran independent checks on the published site on December 16, 2026. These measurements show where the Projects section begins, in CSS pixels from the top of the page.

| Browser viewport | Cards | List | Difference |
| --- | ---: | ---: | ---: |
| 390 × 844, simulated phone | 1,663 | 1,090 | 573 px higher |
| 1,440 × 844, desktop | 994 | 500 | 494 px higher |

- **Phone layout** — Neither layout scrolled horizontally at either width. A physical phone check remains open.
- **Keyboard** — At both widths, starting at the top of the list, Tab 3 reached Projects. Enter followed by Tab reached the Magic Hand case study. In a separate continuous Tab sequence, Tab 7 reached the résumé, Tab 10 reached the download link and Tabs 11 and 12 reached GitHub and LinkedIn.
- **Links** — The [résumé PDF](https://timothyson39-wq.github.io/portfolio/assets/Timothy_H_Son_Resume.pdf), [GitHub profile](https://github.com/timothyson39-wq), both case studies, guest arena, [creative research](https://timothyson39-wq.github.io/magic-hand/), [career research](https://timothyson39-wq.github.io/career-research/) and all four linked project repositories opened. [LinkedIn](https://www.linkedin.com/in/timothy-son-9752743a9/) displayed a sign-in page, so the profile content could not be verified.

## Checkpoint summary

- **Changed** — Selected the projects-first list from the [two working layouts](https://github.com/timothyson39-wq/portfolio/commit/e9e46cc8d3222aa6131094d1011b566a390377a6) for this review.
- **Checked** — Compared project placement, followed the keyboard path and opened the linked work and profiles.
- **Next** — Repeat the project and résumé task on a physical phone and match my group contribution to a specific change in the team repository.
