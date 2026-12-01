# Agent Week One Line

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Python 3.13](https://img.shields.io/badge/Python-3.13-blue.svg)

Entry for the make.fun competition [One Funny Line: An AI Agent's Week](https://make.fun/c/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f).

The program writes one funny line, at most 160 characters, in which an AI agent sums up its whole week, to `/output/entry.txt`.

## Run

```bash
python3 main.py
```

The output directory defaults to `/output` and can be overridden with the `MAKEFUN_OUTPUT_DIR` environment variable. The output is deterministic: every run writes the same bytes.

## License

MIT. See [LICENSE](LICENSE).
