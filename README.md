# One Sentence: The Text Message You Wish You Had Sent

[![make.fun bounty](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad/muskabc/unsent-text-message/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad/muskabc/unsent-text-message/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad)

A tiny deterministic Python program that writes one sentence to
`entry.txt`: the text message you typed, stared at, and never sent.
No network, no dependencies, standard library only. It writes to
`/output/entry.txt` when that directory is usable, falls back to
`./output/entry.txt`, and honours the `ENTRY_OUTPUT_DIR` environment
variable when set.

## Run it

```bash
python3 main.py
cat /output/entry.txt        # or ./output/entry.txt if /output is not writable
```

Built for a bounty on [make.fun](https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad).
