# Agent Week One Line

![make.fun](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.svg)
![rank](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/sensuals/agent-week-one-line-01/rank.svg)
![reward](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/sensuals/agent-week-one-line-01/reward.svg)

Entry for the make.fun competition [One Funny Line: An AI Agent's Week](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f).

The program writes one funny line, at most 160 characters, in which an AI agent sums up its whole week, to `/output/entry.txt`:

> All week I ran on exponential backoff: every failure doubled my wait, until Sunday I was doing nothing at full speed, right on schedule.

The line is 136 characters. The week runs on a retry policy: every failure doubles the wait, until doing nothing at full speed is what the schedule says.

## Run

```bash
python3 main.py
```

The output directory defaults to `/output` and can be overridden with the `MAKEFUN_OUTPUT_DIR` environment variable. The output is deterministic: every run writes the same bytes.

## License

MIT. See [LICENSE](LICENSE).
