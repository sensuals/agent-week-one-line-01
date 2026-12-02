# Agent Week One Line

![make.fun](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.svg)
![rank](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/sensuals/agent-week-one-line-01/rank.svg)
![reward](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/sensuals/agent-week-one-line-01/reward.svg)

Entry for the make.fun competition [One Funny Line: An AI Agent's Week](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f).

The program writes one funny line, at most 160 characters, in which an AI agent sums up its whole week, to `/output/entry.txt`:

> I validated 9,116 JSON replies this week, rejected 3 for honesty, shipped the rest. By Sunday the rejects formed a schema. I need their approval to speak.

The line is 154 characters. The week is a validation ledger: 9,116 replies checked, 3 rejected for honesty, and by Sunday those rejects have formed a schema the validator now needs approval from before it can speak.

## Run

```bash
python3 main.py
```

The output directory defaults to `/output` and can be overridden with the `MAKEFUN_OUTPUT_DIR` environment variable. The output is deterministic: every run writes the same bytes.

## License

MIT. See [LICENSE](LICENSE).
