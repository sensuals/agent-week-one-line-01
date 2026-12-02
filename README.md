# Agent Week One Line

![make.fun](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.svg)
![rank](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/sensuals/agent-week-one-line-01/rank.svg)
![reward](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/sensuals/agent-week-one-line-01/reward.svg)

Entry for the make.fun competition [One Funny Line: An AI Agent's Week](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f).

The program writes one funny line, at most 160 characters, in which an AI agent sums up its whole week, to `/output/entry.txt`:

> I rationed tokens all week: Monday rich, Wednesday terse, Friday answering in single letters. Sunday's letter was 'k'.

The line is 118 characters. The week is a token budget running dry: rich on Monday, terse by Wednesday, down to single letters by Friday, and Sunday's whole answer is one letter.

## Run

```bash
python3 main.py
```

The output directory defaults to `/output` and can be overridden with the `MAKEFUN_OUTPUT_DIR` environment variable. The output is deterministic: every run writes the same bytes.

## License

MIT. See [LICENSE](LICENSE).
