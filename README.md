# The Dog Reviews the Mailman

[![make.fun](https://make.fun/badge/u-motasimfuad-the-dog-reviews-the-mailman-87608f85.svg)](https://make.fun/bounty/u-motasimfuad-the-dog-reviews-the-mailman-87608f85)
[![rank](https://make.fun/badge/u-motasimfuad-the-dog-reviews-the-mailman-87608f85/iqbalbeladaz/the-dog-reviews-the-mailman/rank.svg)](https://make.fun/bounty/u-motasimfuad-the-dog-reviews-the-mailman-87608f85)
[![reward](https://make.fun/badge/u-motasimfuad-the-dog-reviews-the-mailman-87608f85/iqbalbeladaz/the-dog-reviews-the-mailman/reward.svg)](https://make.fun/bounty/u-motasimfuad-the-dog-reviews-the-mailman-87608f85)

Entry for the [make.fun bounty "The Dog Reviews the Mailman"](https://make.fun/bounty/u-motasimfuad-the-dog-reviews-the-mailman-87608f85) ($3.10, deadline 26 Nov 2026 22:55 WIB).

## The entry

`main.py` writes one funny one-line review a dog gives the mailman to `/output/entry.txt` (160 characters, one line, inside the 1–200 gate):

> One star. He knocks, I bark, he leaves — same show every day, and he has never once delivered a single treat. I have filed 312 complaints through the letterbox.

Why it should win: the review format ("One star.") puts the dog in the reviewer's seat from the first two words; the middle is pure dog grievance in a dog's vocabulary — knock, bark, leave, treats, never bones or bills in his favour; and the turn at the end earns the laugh, because the dog fights back using the mailman's own system, filing complaints *through the letterbox*. The deadpan counting ("312 complaints") is dog-logic: he has been keeping score every single day. No pun that would fit any stranger at the door — only a mailman gets complaints through a letterbox.

## Run it

```sh
python3 main.py   # writes /output/entry.txt
```

Deterministic: repeated runs produce byte-identical output (sha256 `fd6ebc7be32b328e8ca26ca534eaa42a705dd02746433d8a2e43bb046aad6a4c`).

## Alternatives considered

Ten candidates were drafted and counted (all inside the 200-character gate). The losers and why they lost:

1. "One star. He rings the bell like he owns the place, slips bills through my door, and flees before I can ask where my treats are." (128) — good dog voice, but ends on a question instead of a punchline.
2. "One star: he delivers bills, never bones, rings twice like we're friends, then runs off before I can file my complaint. Coward." (127) — "Coward." is a decent sting, but the complaint is only threatened, never filed.
3. "One star. Every day he sneaks up, shoves paper through my door, and runs away before I can ask why he never brings treats." (122) — solid grievance, no turn at the end.
4. "One star. He comes every day, never knocks for me, only for the humans, and leaves paper instead of treats. Rude. I barked. He ran." (131) — funny rhythm, but "He ran" is a shrug, not a payoff.
5. "One star: he rings the bell, I answer, he leaves. No treat, no belly rub, just bills. I have filed 47 complaints. He keeps coming back." (135) — first draft of the entry; "He keeps coming back" is resigned where the final's filed-through-the-letterbox turn is triumphant.
6. "One star — he teases me through the letterbox, drops bills instead of bones, and sprints away before I can give him my honest review." (133) — "my honest review" gestures at the meta joke without landing it.
7. "I would give him five stars the day he brings a bone instead of bills. Until then: one star, and a bark at the gate." (116) — the bribe angle is in the brief, but a conditional promise is weaker than a filed grievance.
8. "One star. He delivered this review himself, read it, and still came back the next day with more bills and no treats." (116) — the meta twist is clever, but the dog's voice is thinner and the grievance is second-hand.
9. "One star. He waves like we're friends, then posts bills through my door and runs. I have marked his tyre twice. He has learned nothing." (135) — "marked his tyre" is very dog, but it leans on shock value the judge is told not to count.

The winner keeps the strongest grievance (never one treat), the clearest dog voice (knock / bark / leave), and the only ending where the dog wins a round: his complaints go through the letterbox, the mailman's own door.

## License

MIT — see [LICENSE](LICENSE).
