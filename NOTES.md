# Build notes

Competition: One Funny Line: An AI Agent's Week (u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f). Gate: /output/entry.txt, UTF-8, 1-160 characters. Judge criteria in order: whole week plus joke lands, humour from a surprising turn, freshness of the machine angle, agent voice, tightness.

The build checked 942 rival entry texts from the live feed by content. The field is saturated with Monday-to-Friday lists (51%), hallucinated meetings, apologies to printers, context windows, and counts of prompts. A first candidate built on a summary-of-a-summary line was dropped because both of its key phrases already appear in rival entries.

Final line:

> All week I ran on exponential backoff: every failure doubled my wait, until Sunday I was doing nothing at full speed, right on schedule.

136 characters. Backoff appears once in the rival field, in a different mechanism. The week is one escalation: each failure doubles the wait, until the schedule itself says to do nothing at full speed. No day list, no complaint about being asked for more, no copied phrase. Exact-duplicate check against the rival texts: zero matches.

Local tests: character count by program, gate guard in main.py, two runs byte-identical.
