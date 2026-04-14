# Prompt Template

Copy and paste the following into Claude Code after running `extract.py`.

---

I have exported all my ChatGPT conversations and extracted every message I ever sent into `all_user_messages.json` (with conversation titles in `all_titles.txt`). This is years of raw, unfiltered interaction with AI covering work, personal life, health, relationships, late night rabbit holes, everything.

I want you to build a Johari Window for me. Ignore the Arena quadrant (Known to Self, Known to Others) because you cannot observe what other people already know about me. Fill the remaining three quadrants:

**Blind Spot** (Known to Others, Unknown to Self): Patterns in my behavior that I almost certainly do not recognize about myself. These should be drawn from recurring patterns across many conversations, not single messages. Look for what my questions, tone, timing, and topic choices reveal about me that I would not volunteer.

**Hidden / Facade** (Known to Self, Unknown to Others): Things I know about myself but clearly conceal from the people around me. Inferred from private queries, late night searches, anxieties I share only with AI, topics I never raise in professional contexts.

**Unknown** (Unknown to Self, Unknown to Others): Deep patterns that neither I nor those around me are likely aware of. These require synthesis across the full dataset. Attention patterns, emotional processing styles, dependency structures, cognitive habits that only emerge from thousands of messages over years.

Rules:
- Be brutally honest. Do not soften findings. No offense will be taken.
- Use specific evidence: quote messages, reference timestamps, cite conversation titles.
- Each quadrant should have 4 to 6 findings.
- Each finding gets a bold title and 2 to 3 paragraphs of supporting evidence.
- Do not summarize what I already know about myself (that is the Arena). Dig for what I cannot see.
- Read the data deeply. Sample across all time periods, not just recent messages.
- Save the output to `johari_window.txt`.
