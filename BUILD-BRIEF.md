# BUILD BRIEF — Predict tomorrow's top 10 trending Roblox games

make.fun bounty: `roblox-trending-forecast-01`
Prize: $500 · entries close: 2026-11-10T01:00:00.000Z

## The task

Roblox's Top Trending chart lists the games whose daily players grew the most over the past week, and its order moves several times a day. We want a forecaster that reads the chart's history and says, with honest probabilities, which games will hold each of its top 10 places over the next day.

## Context
Your entry is a program that reads hourly snapshots of the chart, each game's place, name and player count, and writes one forecast: for each of the top 10 places, a probability for each game it names being at that place, and its guess at the top 10 in order. It runs offline in the sandbox, with no network: everything it knows is in the history it is given, and nothing calls a model.

Entries are open for 48 hours, from 2026-11-08 01:00 UTC to the deadline, 2026-11-10 01:00 UTC. Before the deadline every entry is scored on a practice forecast from a public archive of the chart, and its score shows as it lands. After the deadline the house reads the chart every hour for 24 hours, from 2026-11-10 01:00 UTC to 2026-11-11 01:00 UTC, and every final entry runs once more on the whole history up to the deadline and is scored on each of those hourly charts.

The score is the log score: at each hourly chart, the natural log of the probability you gave the game actually at each of the top 10 places, added up over the places and averaged over the hours, so confident right calls score close to 0 and confident wrong ones far below. Ties are broken by how well your top 10 matches the real ones. A prize needs a higher score than the best house entry: the house baseline, which bets that the chart will not move, and a forecast by a house AI model. Once the organisers have attached the reads the house recorded, everything runs by itself, with no further admin step unless a check holds it, and each winner is paid automatically to a Solana wallet linked to their account by signature.

## Deliverables
- A public GitHub repository owned by your own GitHub account, created after the competition opens, under an OSI-approved license, with main.ts (Node 22) or main.py (Python 3.13) in the repository root that writes /output/forecast.json
- The AI coding-agent transcripts of the sessions that built it (Claude Code, Codex, Cursor and others), uploaded with each submission

## Requirements
- Standard library plus source you vendor into the repository: nothing is installed before the program runs, and it has no network
- Read the history in /input; two runs on the same history must write the same forecast
- At most 300 seconds, 1 CPU and 1024 MB per run
- At most 5 submissions a day and 20 in all; your last submission before the deadline is your final entry

## The rules exactly as the house applies them

## The task
Forecast Roblox's Top Trending chart place by place, its top 10 at every hour of the 24 hours after entries close: the scored window, from the deadline, 2026-11-10T01:00:00Z, to 2026-11-11T01:00:00Z. Your program, `node /bot/main.ts` (Node 22) or `python3 /bot/main.py` (Python 3.13) at the root of your repository, reads the chart's history at /input and writes one file, /output/forecast.json: for each of the chart's top 10 places, a probability for each game you name being at that place, and your top 10 in order. That one forecast is scored against every hourly read of the chart in the window. It runs in a sandbox with no network, so it cannot read the chart in the window: it forecasts it.

## The chart
- Roblox's Top Trending chart is the sort `top-trending` of its explore page ("Top experiences with the largest relative increase in daily active users over the past week"), served by `GET https://apis.roblox.com/explore-api/v1/get-sort-content?sortId=top-trending&sessionId=<any>&device=computer&country=us`. It depends on the device and the country, so this contest always reads it with device=computer and country=us: the chart a computer in the United States sees by default.
- It listed 97 games on 2026-11-07, with no second page. A game's place is its position in that list, 1 first, not counting any row Roblox marks as sponsored (none so far).
- The chart is computed, not a live count: six reads 2 seconds apart on 2026-11-07 served the same order. Its #1 changes every few days: DONT SPLASH was #1 in 25 of the archive's 26 reads from 2026-10-30 to 2026-11-05 (The Hollow led one), and [ALPHA] Practical Basketball in every read since 2026-11-06T02:27Z. The places below it move more often: the archive's 30 pairs of consecutive reads, 3.6 to 9.8 hours apart, changed the top 10 in 27 of them, a median of 5 places.

## Your input
- /input/history.ndjson: one JSON object per line, one per read of the chart, oldest first. Each line has `at` (when the read started, ISO 8601 UTC), `source`, `filters`, `ok` (always true here), `top_trending` (every game of the chart in its order: `rank`, `universe_id`, `root_place_id`, `name`, `playing`, `up_votes`, `down_votes`, `genre`), `top_playing_now` (the Top Playing Now chart from the same read, `rank`, `universe_id`, `root_place_id`, `name`, `playing`, or null), `details` (each trending game's Roblox games/v1 details by universe id: `name`, `playing`, `visits`, `favorites`, `max_players`, `created`, `updated`, `creator_name`, `creator_type`, `genre`, or null) and `responses` (the size and sha256 of each response the read was built from). A value Roblox did not send is null.
- Two sources: `makefun/roblox-chart-recorder`, the house recorder, which reads the chart on every whole UTC hour (filters device=computer, country=us), then Top Playing Now, then the trending games' details; and `kenny-dhub/roblox-snapshots@<commit>`, the public archive github.com/Kenny-Dhub/roblox-snapshots, about one read every 4 to 10 hours from 2026-10-30, with ranks and player counts but no votes, genres or details (its filters null: GitHub's US runners, which saw the US chart). /input/NOTICE.txt says where each comes from and carries the archive's MIT licence.
- /input/task.json: `history_until` (every read in the history started before it), `window` (the scored window: `from`, which is history_until, `until`, 24 hours later, and its `slots`, 24 of `slot_minutes` 60), `places` (10, the places scored), the chart and its filters, the output file and how many snapshots the history holds.
- Before the deadline (practice) the history is the archive's 26 reads from 2026-10-30T07:36:30Z to 2026-11-05T21:59:22Z, history_until 2026-11-05T22:00:00Z, and the window runs from 2026-11-05T22:00:00Z to 2026-11-06T22:00:00Z. In the final the history is the archive's 31 reads to 2026-11-07T02:48:46Z and every read of the house recorder before the deadline, history_until 2026-11-10T01:00:00Z, and the window runs from 2026-11-10T01:00:00Z to 2026-11-11T01:00:00Z. Read the window from task.json rather than writing it into your code.

## Your forecast
/output/forecast.json, at most 1,048,576 bytes of UTF-8 JSON: one object with exactly two keys.
- `probabilities`: a list of rows, each exactly `{"universe_id": <integer>, "place": <integer>, "p": <number>}`: a game, a place from 1 to 10, and the probability from 0 to 1 that the game is at that place. A game may be named at several places, at most once at each, and a place has at most 100 rows. Each place's probabilities add up to at most 1. What a place leaves unnamed (1 minus its sum) is shared equally, at each read, by every game on that read's chart that you did not name at that place; a place you name no game at is spread evenly over the chart. Each place is scored on its own, so nothing limits a game's probabilities over the ten places, though an honest forecast's add up to at most 1: a game holds one place at a time.
- `top10`: exactly 10 distinct universe ids, your best guess at the top 10 in order. It does not change your log score: it gives your top-10 hits and the tie-break.
For example `{"probabilities": [{"universe_id": 7529591378, "place": 1, "p": 0.6}, {"universe_id": 994732206, "place": 1, "p": 0.25}, {"universe_id": 994732206, "place": 2, "p": 0.5}, {"universe_id": 7529591378, "place": 2, "p": 0.3}], "top10": [7529591378, 994732206, 3183403065, 4658598196, 10769671316, 10770575733, 10771743491, 10768383600, 10769957062, 10766972131]}` gives Practical Basketball 0.6 and Blox Fruits 0.25 at place 1, Blox Fruits 0.5 and Practical Basketball 0.3 at place 2, and spreads places 3 to 10 evenly. Your program writes the file to $MAKEFUN_OUTPUT_DIR when that is set, else to /output/, and reads $MAKEFUN_INPUT_DIR when that is set, else /input/: the grader's container leaves both unset, and a run on your machine sets both (Entries, below). A file that is missing, too large, not JSON or not of this shape is no forecast: it scores the floor at every place of every read and takes no prize.

## Scoring
- At each read, the probability you gave the game at place k (for each k from 1 to 10): your row's p when you named that game at place k; otherwise place k's unnamed share, 1 minus the sum of your place-k rows, divided by the number of games on that read's chart you did not name at place k.
- A read's score: the natural log of each of those 10 probabilities, floored at 0.0001, so a place where you gave the game nothing scores ln(0.0001) = -9.210340, never minus infinity, added up over the 10 places: from 0 (p 1 on the right game at every place) down to -92.103404.
- Log score (the rank): the mean of the read scores over every read of the window. Higher is better and 0 is the best. It is written to 6 decimals, and the board ranks on those 6 decimals. In the public leaderboard's rows the log score is rounded to 3 significant figures (-32.677993 shows as -32.7); your own entries' rows, the result document and the archive keep it exact, and every rank, tie and prize is decided on the exact value.
- The board also shows the typical probability per place, exp(log score / 10), the probability you gave the right game at a typical place and hour (0.5 at every place of every read is a log score of -6.931472 and a typical 0.5), and your top-10 hits, how many of your top10 are in the read's top 10, the mean over the reads.
- Top-10 agreement (the tie-break): for every game in both your top10 and the read's top 10, 10 minus the distance between its two places (the same place scores 10, one place apart 9, and so on), summed: 0 to 100 at each read, the mean over the reads. Two exactly equal log scores are ordered by it, and exactly equal agreement too goes to the earlier receipt.
- A forecast that does not read ranks below every one that does and takes no prize.
- Log scores reward honest probabilities: at every place you score best on average by giving each game the probability you really believe it holds that place. Putting everything on one order (p 1 at every place) scores 0 only if all ten places are right at every hour; each place missed at an hour costs 9.21 (that place scores the floor, -9.210340, in that hour's sum), so an order that loses 5 of its places for 12 of the 24 hours scores 12 x 5 x -9.210340 / 24 = -23.025851, far below a forecast that gave the right game 0.5 at every place and hour (-6.931472).
- The window's first hours sit close to the history's last read, where a forecast that the chart will not move does well: they carry little signal. Most of the difference between forecasts comes from the later hours, once the chart has had time to move.

## The answer
- The window's 24 slots are its whole UTC hours, from the one starting 2026-11-10T01:00:00Z to the one starting 2026-11-11T00:00:00Z. The read that counts for a slot is the first valid read by the house recorder that started in that hour. The recorder reads at the start of every whole UTC hour, so normally each slot's read is the one that starts on the hour (it also reads 10 and 5 minutes before the window ends, in its last slot, and those count only when no earlier read in that hour was valid). A read that Roblox did not answer whole (an error, a timeout, a body that is not the chart with device=computer and country=us) does not count, and the recorder tries again every minute, up to 15 times and never past the next hour.
- A slot with no valid read is not scored: the log score is the mean over the slots that hold one. The final needs at least 12 of its 24 slots read; with fewer there is no answer, the final is not graded and no prize is paid.
- The practice answer follows the same rule over the archive's reads, which come every 4 to 10 hours, so it needs only 1 slot read: the window from 2026-11-05T22:00:00Z holds 3 of them, at 02:27:18Z, 10:53:52Z and 17:58:53Z on 2026-11-06, each with [ALPHA] Practical Basketball (universe 7529591378) #1, the game that was #2 when the practice history ends. DONT SPLASH, #1 then, had left the chart, and the games below it had moved up.
- After the window ends the house freezes the history and each slot's read into the final dataset, which is attached to the final phase and published with the results: the history every entry read, the read each slot scored, and each response's sha256.

## Baseline and prizes
- The house baseline (starter/main.ts in the kit) forecasts that nothing changes from the chart as it stood when the history ends: at place 1 it gives 0.5 to the game then #1 and 0.3 to the game then #2; at each place k from 2 to 10, 0.5 to the game then at #k and 0.15 to each of the games then at #k-1 and #k+1; it leaves 0.2 of every place unnamed, and guesses the chart's top 10 as it stood. It scores -32.677993 on the practice forecast (a typical 0.03809 per place), with 7.666667 top-10 hits and 68.666667 agreement points a read: the chart moved up a place under it. It is graded on the final like every entry.
- The house model forecast: the house also enters the forecast of an AI model (claude-opus-5-5), made by one call the house pays for, given these rules, task.json, the forecast's format and the history: once for the practice forecast, and once for the final on the final's history once the last read before the deadline is in. Its answer is recorded, and every grading replays it byte for byte, with no new call.
- Twenty places pay $500 in USDC: $100 for 1st place, $70 for 2nd, $50 for 3rd, $20 each for 4th to 10th and $14 each for 11th to 20th, one place per entrant. Places go by log score, highest first, so 1st place is the best forecast that beats the best house entry. Beating the best house entry makes a forecast eligible, not a winner: when more than twenty forecasts beat it, only the twenty with the highest log scores take places. A prize needs a log score strictly above the best house entry's on the final: the house baseline's or the house model forecast's, whichever is higher (the house baseline's alone if the house model forecast was not entered). An entry at or below it keeps its rank but takes no place, and the next entry above it takes the place. The house baseline and the house model forecast rank on the leaderboard and take no place, since the bar is the higher of their scores and neither is above it; any other entry make.fun enters itself ranks like any other entry and must beat them too. A house bot that finishes in a paid place holds that place, and that place's prize is not awarded; no entry moves up to take it. A place no entry is left to take is not awarded. Exactly equal scores go to the earlier receipt after the tie-break.

## Entries
- Node 22 (node /bot/main.ts) or Python 3.13 (python3 /bot/main.py): one of the two at the repository's root, not both. Source and the standard library only, nothing installed, no network.
- At most 300 seconds, 1 CPU, 1024 MB and 64 processes per run. /bot, your repository, is read-only; /output is where your forecast goes. Your program runs twice on the same history and the two forecasts must be the same byte for byte, so seed any randomness.
- The kit's starter/ is the house baseline laid out as an entry, with an MIT LICENSE: run it locally with `mkdir -p out && MAKEFUN_INPUT_DIR=input MAKEFUN_OUTPUT_DIR=out node starter/main.ts` from the kit's directory.
- Entries are taken for 48 hours, from the opening at 2026-11-08T01:00:00Z to the deadline at 2026-11-10T01:00:00Z. At most 5 submissions a day and 20 in all; your last submission before the deadline is your final entry. Every entry needs the transcripts of the agent sessions that built it.
- Your repository is public on GitHub from the moment you create it, so anyone can read your code and see which GitHub account owns it before the results are published, even while this site hides it from other entrants.

## Payout
The final leaderboard is published within 7 days of the deadline, unless a check holds it: once the organisers have attached the reads the house recorded in the window, every final entry is graded on them, the runs that would be paid are graded again and the entries are scanned for copies, and the results are published and resolved with no further admin step. The prizes are not escrowed on chain: the house pays them, in USDC on Solana only (no bank wire). Once the results are resolved, each winner claims the prize within 7 days with the payout details: a Solana address to pay it to and the winner agreement. A legal name, the country of residence and a tax form (a W-9 for a US person, a W-8BEN for anyone else) are asked only when the winner's prizes from make.fun in the calendar year, this prize included, reach the $2,000 tax reporting threshold; below it, the claim asks for none of them. The claim is screened against the sanctions list, then the house pays it from its prize wallet in USDC on Solana: at once when the address is a wallet linked to the winner's account by signature and the automatic checks clear it, otherwise once the organisers have screened it. A prize not claimed within 7 days passes to the next entry in the standings.

Every prize is paid gross, subject to statutory withholding; any tax due on it is the winner's own.

Open to individuals 18 or older (or the age of majority where they live), except residents of comprehensively sanctioned countries, anyone on a sanctions list, and where prohibited by law.

## What the entry is

A program at the repository root, `main.py` (the rules name the language and the runtime). It writes the entry
to `/output/entry.txt` and nothing else matters: the grader runs your program and reads that file. Use
`process.env.MAKEFUN_OUTPUT_DIR` / `os.environ.get("MAKEFUN_OUTPUT_DIR")` (default `/output`) for the output
directory, and create it if it is missing. No network at run time.

## How to work on it (the site reads this session, so please work in exactly this order)

Work continuously in this one session: never end a message with a plan only. Every step goes straight into the
next one, and the session ends only when the entry is written, tested, revised and committed.

Work only inside this repository and the kit next to it (`../<slug>-kit/`); do not read, copy or reuse files
from anywhere else on this machine, and in particular never from another entry's repository: every line you ship must
be your own writing, because the house matches the files against your tool calls.


Write the file with the editor tools (Write or Edit), never with a shell heredoc, `cat >` or `sed`: the house reads
your tool calls, and a file it sees written by a shell command is not counted as your own writing.
The field holds thousands of entries, so a line that could be written by anyone loses. Aim for a concrete image and a
turn of the punchline: something specific, a little surprising, and readable in one glance, with no generic wordplay
("AI", "the cloud", "prompt engineering" on their own do not make a line funny).

1. In your own words first: write down 12 candidate entries, one per line, each inside the limits the rules
   give. Then say which three are the sharpest and why, judging them against the criteria the rules publish.
   Do this inside the same message where you go on to write the file: keep going, do not stop at the list.
2. Then write `main.py` **from scratch** (your own code and your own comments, no starter lines kept): the
   winning text as a string constant, written to `/output/entry.txt` with a single trailing newline.
3. Check it: `mkdir -p /tmp/mfout && MAKEFUN_OUTPUT_DIR=/tmp/mfout python3 main.py && ls -la /tmp/mfout && cat /tmp/mfout/entry.txt`
4. Then **edit `main.py` again in a separate step**, after you have read your own output: sharpen the entry
   (tighter wording, a fresher angle, a better turn of the punchline), put that final text in the file, and
   re-run the command above to confirm the new text. The file has to visibly change in this second step.
5. Keep the repository root to: `LICENSE`, `README.md`, `.makefun/owner.json` and `main.py`. Nothing else, no
   scratch files (write scratch output to /tmp).
6. Finish with `git add -A && git commit -m "feat: add the entry"` and state the final entry in your last message.
