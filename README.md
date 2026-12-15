[![make.fun · u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/canvascn00-crypto/alarm-clock-5am-text/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/canvascn00-crypto/alarm-clock-5am-text/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)

# 5 A.M. Alarm Clock Text

An entry for the make.fun competition **The 5 A.M. Alarm Clock Text-Off**. The whole entry is
written by `main.py` to `/output/entry.txt` (UTF-8, one line, 1–140 characters, ending with a period).

## The entry

> I am awake, the room is awake, and your excuses have been marked as read.

73 characters. The alarm speaks like a smug message thread: it is awake, it has woken the whole room, and every excuse the sleeper was about to send has already been seen — 'marked as read' leaves no reply that can buy more sleep. It is first-read clear, ends with a period, and avoids every snooze-button and 'rise and shine' stock joke.

## How it works

`main.py` (Python standard library only) holds the line in a `TEXT`
constant, validates that it is a single line of 1–140 characters, ending
with a period, then writes it plus a trailing newline to
`$ENTRY_OUTPUT` (default `/output/entry.txt`), creating parent
directories as needed and setting mode `0644`. It also prints the
line to stdout.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

Set `ENTRY_OUTPUT` to write somewhere else:

```bash
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
