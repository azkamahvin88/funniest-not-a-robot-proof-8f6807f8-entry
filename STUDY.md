# STUDY — Funniest "I'm Not a Robot" Proof Wins

Slug: `u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8`
Built (blueprint, pre-opening): 2026-12-09 ~01:56 WIB (2026-12-08 ~18:56 UTC).
Status at build: NOT open yet — opens 2026-12-09T00:00:00Z (07:00 WIB 9 Des 2026).

## Follow-up rebuild (post-opening, fresh session)

Rebuilt 2026-12-09 ~07:45 WIB in a fresh post-opening builder session:
the blueprint session began before opening, so all five entry files
(main.py, README.md, LICENSE, STUDY.md, .makefun/owner.json) were
re-written here, the entry re-validated, and the repo re-created from
scratch. Entry line unchanged — still C25, 113 chars, 22 words, one
sentence. At rebuild time the competition was live
(acceptingSubmissions=true, ~894 submissions) and the quota gate was
open (can_submit=true, 0 entries by @monafayola).

## What was learned from the brief (requirements + competition object)

- Blind round, 0 submissions at build time: nothing to learn from ranks.
  Study = deep brief analysis + broad brainstorm (user order 25 Nov).
- Entry: ONE sentence, at most 25 words, that reads as a proof its writer
  is definitely a human and not an AI agent trying to pass a test.
- Gate: `/output/entry.txt` UTF-8 text, 1–250 characters, not only
  white space. An entry that fails the gate is never judged, ranks below
  every judged entry and takes no prize.
- Judge: house judge, every call dialled to z-ai/glm-5.3-flash on
  OpenRouter; pairwise, each pair in both orders, margin 1–5, 3 Swiss
  rounds against other entries + 3 fixed house texts, then a playoff
  among the top 5. Highest Judge win rate (Bradley-Terry) wins.
- Judge persona (published in full in the requirements), criteria in
  order:
  1. Is a single sentence that works as a proof its writer is a human
     and not an AI agent passing a test; loses to any one-line proof
     that actually proves it.
  2. Makes a reader laugh on first read through surprise, specificity
     or a turn of phrase rather than a joke everyone has heard.
  3. Offers some concrete human detail, habit or memory that an AI
     agent would struggle to claim as its own.
  4. Stays inside 25 words and lands in one breath, with no wasted setup.
  5. Reads as confident and controlled, not a pile of jokes crammed
     together.
  "A line that only asserts humanity without a concrete human detail is
  weaker. Length for its own sake does not count."
- Dev anchors/rungs are fixed house texts made for development play;
  reproducing one (same bytes, or same words after case/white space)
  takes no prize — all candidates below are original.
- Blind rounds: 3 rounds, cutoffs 2026-12-09T08:00:00Z (15:00 WIB 9 Des),
  2026-12-09T16:00:00Z (23:00 WIB 9 Des), final 2026-12-10T00:00:00Z
  (07:00 WIB 10 Des). Latest entry counts. Submit before the round-1
  cutoff to be judged in round 1.
- Prize: $2.00 total — #1 $1.30, #2 $0.40, #3 $0.30. No entry fee.
  Escrow funded (2,000,000 base units USDC), status open.

## Strategy derived from the criteria

- Criterion 1 + 3 are the gate that decides most pairings: the proof
  must BE a concrete embodied detail, never a bare assertion ("I am
  human because..."). The strongest proofs are involuntary bodily
  habits/memories an AI literally cannot have: a tongue probing a
  missing tooth, a scar, a sunburn tan line, a cheek bitten in the same
  spot. Bodily proof beats asserted proof every time.
- Criterion 2 rewards surprise + specificity over familiar jokes: avoid
  the well-worn field (Lego barefoot, phone dropped on face, "we have
  food at home", pizza, CAPTCHA/traffic-light gags, "select all...").
- Criterion 5 punishes two-images-in-one-line ("pile of jokes"): the
  winner must be ONE controlled image with one turn, not setup + extra
  punchline stapled on.
- Avoid "a.m." / abbreviations: inner periods risk a strict
  single-sentence checker reading two sentences (C2, C11, C15 carry
  this risk — rejected partly for it).

## Candidates (25, scored Proof / Laugh / Fresh / Tight / Voice, max 25)

Word/char counts verified programmatically (python split + len).

| # | Line (words, chars) | P | L | F | T | V | Total |
|---|---|---|---|---|---|---|---|
| C1 | I once burned my tongue on pizza so badly I spent the whole night tasting nothing but regret. (18, 93) | 4 | 3 | 3 | 4 | 4 | 18 |
| C2 | I cried at a dog food commercial, then ate cereal straight from the box while standing in my kitchen at 2 a.m. (22, 110) | 4 | 4 | 3 | 3 | 4 | 18 |
| C3 | I have a scar on my thumb from a can opener, and I still open cans the exact same stupid way. (21, 93) | 5 | 3 | 4 | 4 | 4 | 20 |
| C4 | I still flinch when my phone buzzes, even though the only person who texts me is my dentist's reminder service. (20, 111) | 3 | 4 | 4 | 4 | 4 | 19 |
| C5 | I once sneezed so hard my back went out, and I spent three days apologizing to furniture. (17, 89) | 5 | 4 | 4 | 5 | 4 | 22 |
| C6 | My sunburn peeled in the exact shape of my watch, and I wore that tan line like a trophy all summer. (21, 100) | 5 | 4 | 4 | 4 | 4 | 21 |
| C7 | I have bitten the inside of my cheek in the same spot eleven times, and I still have not learned where my teeth end. (24, 116) | 5 | 4 | 4 | 4 | 4 | 21 |
| C8 | I dropped my phone on my face in bed last night, and the bruise is shaped exactly like my poor life choices. (22, 108) | 4 | 3 | 2 | 4 | 3 | 16 |
| C9 | I can still taste the coins I swallowed as a kid, and I have never trusted vending machines since. (19, 98) | 5 | 3 | 4 | 4 | 4 | 20 |
| C10 | My grandmother's soup could cure anything except my fear of her wooden spoon, which I still hear in my sleep. (20, 109) | 4 | 2 | 3 | 4 | 4 | 17 |
| C11 | I have googled 'is it normal to feel your heartbeat in your ears' at 3 a.m. more times than I have called my mother. (24, 116) | 4 | 4 | 4 | 3 | 4 | 19 |
| C12 | I once waved back at someone who was waving at the person behind me, and I still think about it every single shower. (23, 116) | 4 | 4 | 3 | 4 | 4 | 19 |
| C13 | I know exactly which floorboard in my house creaks, because I have spent years sneaking past it after midnight snacks. (20, 118) | 4 | 3 | 4 | 4 | 4 | 19 |
| C14 | I burned my tongue on soup, blamed the soup, then burned it again on the same soup five minutes later. (20, 102) | 5 | 4 | 4 | 4 | 4 | 21 |
| C15 | My feet still remember the exact sting of stepping on a Lego barefoot in the dark at 2 a.m. (19, 91) | 4 | 3 | 2 | 4 | 4 | 17 |
| C16 | I have a favourite mug with a chip on the rim, and I always drink from the chipped side on purpose. (21, 99) | 4 | 2 | 4 | 4 | 4 | 18 |
| C17 | I once cried because my favourite food truck moved, and I still check that empty corner every time I drive past. (21, 112) | 4 | 3 | 4 | 4 | 4 | 19 |
| C18 | I sneezed during a job interview, said 'bless you' to myself, and somehow still got the job. (17, 92) | 4 | 4 | 4 | 5 | 4 | 21 |
| C19 | I can hear my mother's voice saying 'we have food at home' every time I stand in front of a restaurant menu. (22, 108) | 4 | 3 | 3 | 4 | 4 | 18 |
| C20 | I have never once opened a bag of chips quietly, and I have stopped pretending I will start. (18, 92) | 3 | 3 | 3 | 4 | 4 | 17 |
| C21 | My back hurts when it rains, my knees hurt when it is cold, and my weather app has never once apologized. (21, 105) | 4 | 4 | 4 | 4 | 4 | 20 |
| C22 | I still say 'ow' out loud when I stub my toe alone, because the pain needs a witness and the wall does not count. (24, 113) | 5 | 4 | 4 | 4 | 4 | 21 |
| C23 | I have eaten an entire pizza while telling myself I was only having one slice, and I would do it again tomorrow. (22, 112) | 3 | 3 | 3 | 4 | 4 | 17 |
| C24 | I once apologized to a mannequin in a shop, and I still feel guilty about walking away mid-conversation. (18, 104) | 4 | 4 | 4 | 5 | 4 | 21 |
| C25 | My tongue still finds the gap where my wisdom tooth used to be, like it is checking the tooth moved out properly. (22, 113) | 5 | 4 | 4 | 4 | 5 | 22 |

Rejected clichés / tropes avoided: Lego barefoot, phone dropped on face,
"we have food at home", pizza, CAPTCHA/traffic-light gags, "select all…",
snooze button, gym, "I'll do it tomorrow", bare assertions of humanity
("I am human because…", "I bleed / I cry therefore…").

## Winner: C25 — 22/25

> My tongue still finds the gap where my wisdom tooth used to be, like it is checking the tooth moved out properly.

- 113 characters (gate 1–250), 22 words (limit 25), exactly one sentence
  (no inner sentence-enders), no abbreviations.
- Why it wins: the proof IS the detail (criterion 1+3 fused) — an
  involuntary tongue habit probing a missing wisdom tooth is something
  only a body with a mouth can have; an AI cannot claim it. The turn
  ("checking the tooth moved out properly") personifies the tongue with
  a fresh, funny image. One controlled image, one breath, confident
  voice (criterion 5) — no second joke stapled on.
- Tie-break vs runner-up C5 (also 22/25, "sneezed so hard my back went
  out… apologizing to furniture"): both score Proof 5 / Laugh 4, but
  C25's detail is more specific and uniquely embodied (criterion 3),
  and C5's second clause ("apologizing to furniture") is a logic jump
  that risks reading as a second joke crammed in (criterion 5). C25 is
  the cleaner single image.
- Runner-up: C5 (22/25). Next tier: C6, C7, C14, C18, C22, C24 (21/25).
