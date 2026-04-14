# JohariLLM

**Use your ChatGPT history to build a Johari Window of yourself.**

## The Story

I was watching a YouTube video on the Smarter Every Day channel by Destin Sandlin, where he interviewed his friend Daylan Woodall about the Johari Window. Essentially, the Johari Window is a psychological tool used to improve self awareness and mutual understanding between individuals. I was impressed by how Destin used the concept to reflect on himself and invited Daylan to "judge" him, helping to identify his own blind spots.

It got me thinking: who knows more about me than they probably should? AI applications. So I decided to export my data from ChatGPT and used Claude Code to perform a Johari Window analysis on myself. I instructed it to ignore the "Arena," the Open quadrant representing information that is already known to both myself and the public, so I could focus on what the AI sees that I might not.

I actually went through with it. I built the analysis from 13,031 messages spanning 3.3 years. The results? Not exactly "impressive" in my book, but definitely eye opening. Would I advise you to try it? Why not! Is it a privacy nightmare? Without a doubt.

## What is the Johari Window?

The Johari Window has four quadrants:

```
                    Known to Self       Unknown to Self
                 ┌──────────────────┬──────────────────┐
 Known to Others │     Arena        │   Blind Spot     │
                 │  (excluded)      │                  │
                 ├──────────────────┼──────────────────┤
Unknown to Others│   Hidden /       │    Unknown       │
                 │   Facade         │                  │
                 └──────────────────┴──────────────────┘
```

This pipeline fills three of the four quadrants. The Arena is excluded because an LLM reading your private messages cannot determine what other people already know about you.

**Blind Spot** — Patterns in your behavior that others can see but you cannot. The AI identifies these from recurring habits, tonal shifts, timing patterns, and topic choices across thousands of messages.

**Hidden / Facade** — Things you know about yourself but keep from others. The AI infers these from private queries, late night searches, anxieties shared only with a chatbot, and topics that never appear in your professional life.

**Unknown** — Deep patterns that neither you nor those around you are likely aware of. These only emerge from synthesizing years of data: attention patterns, emotional processing styles, cognitive habits, dependency structures.

## Privacy Warning

**This will surface deeply personal things about you.** Your ChatGPT export contains years of unfiltered thoughts, medical questions, relationship concerns, financial anxieties, 3 AM rabbit holes, and everything in between. You are feeding all of it to an LLM for psychological analysis.

Before you proceed, understand:

- Your raw data stays local. The `.gitignore` prevents it from being committed. But you are still sending it through Claude Code, which means it passes through Anthropic's API.
- The analysis output (`johari_window.txt`) will contain brutally honest observations about you. It may identify things you have never articulated to yourself.
- This is not therapy. It is pattern recognition at scale. Take it seriously, but not literally.
- **Never push your `RAW/` folder, `all_user_messages.json`, or `johari_window.txt` to a public repo.**

## How to Use

### Prerequisites

- Python 3.8+
- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) installed and authenticated

### Step 1: Export your ChatGPT data

Go to [ChatGPT](https://chat.openai.com) → Settings → Data Controls → Export Data. You will receive an email with a download link. Unzip it. You should see files like `conversations-000.json`, `conversations-001.json`, etc.

### Step 2: Clone this repo

```bash
git clone https://github.com/alifaris/JohariLLM.git
cd JohariLLM
```

### Step 3: Add your data

Create a `RAW/` folder and copy your ChatGPT export JSON files into it:

```bash
mkdir RAW
cp /path/to/your/export/conversations-*.json RAW/
```

### Step 4: Extract your messages

```bash
python extract.py
```

This produces two files:
- `all_user_messages.json` — every message you ever sent, sorted chronologically
- `all_titles.txt` — conversation titles ranked by frequency

### Step 5: Run the analysis

Open Claude Code in this directory and paste the prompt from [PROMPT.md](PROMPT.md):

```bash
claude
```

Then paste the prompt. Claude will read your extracted messages, analyze them deeply, and write the results to `johari_window.txt`.

### Step 6: Read your results

```bash
cat johari_window.txt
```

Brace yourself.

## How It Works

The pipeline is intentionally simple:

1. **extract.py** reads the ChatGPT export format (nested JSON with mapping dictionaries, mixed content types, metadata) and flattens it into a clean list of your messages with timestamps and conversation titles.

2. **Claude Code** does the actual psychological analysis. It reads thousands of your messages, identifies recurring patterns across years of data, and fills three quadrants of the Johari Window with specific, evidence-backed findings.

The Python script is ~80 lines with zero dependencies. The analysis quality depends entirely on the LLM.

## FAQ

**Can I use a different LLM?**
The prompt in `PROMPT.md` is model-agnostic. You could paste it into any LLM that can handle large context. Claude Code is recommended because it can read large files directly and write the output for you.

**How much data do I need?**
More is better. A few hundred conversations will give surface-level patterns. A few thousand will reveal things you genuinely did not know about yourself.

**Will the results be accurate?**
They will be pattern-based observations, not clinical diagnoses. Some findings will be spot on. Others will be projections or misinterpretations. The value is in what makes you stop and think, not in taking every finding as truth.

**Can I run this on other chat exports?**
Not out of the box. The `extract.py` script is written for the ChatGPT export format. Adapting it for other platforms (Claude, Gemini, etc.) would require modifying the parser.

## License

MIT
