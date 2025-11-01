# How I Calculated the Cost for Analyzing 1 Minute of Audio

## Overview

Your audio analysis pipeline has **two main components**:

1. **Whisper Transcription** (runs locally) → **FREE**
2. **Gemini API Analysis** (cloud-based) → **PAID**

The total cost = Whisper cost + Gemini cost = $0 + Gemini cost

---

## Step-by-Step Calculation Method

### Step 1: Identify the Workflow

I examined your codebase and found:

1. **`transcription.py`**: Uses OpenAI Whisper (local model) to convert audio → text
   - This runs on your machine, so **no API costs**

2. **`analysis.py`**: Uses Google Gemini API to analyze the transcription
   - This calls Google's API, so **this costs money**

3. **`prompts.py`**: Contains the prompt template sent to Gemini

### Step 2: Calculate Token Usage

For Gemini API, you pay per **token** (input + output). I estimated:

#### A. Input Tokens (what you send to Gemini)

```
Input Tokens = System Context + Prompt Template + Transcription Text
```

**Breakdown for 1 minute of audio:**

1. **System Context** (`SYSTEM_CONTEXT` in prompts.py)
   - ~50 tokens
   - This is the fixed instruction about being an expert analyst

2. **Prompt Template** (`ANALYSIS_PROMPT_TEMPLATE` in prompts.py)
   - ~800 tokens
   - This is the detailed analysis instructions and JSON structure
   - This is fixed regardless of audio length

3. **Transcription Text** (varies with audio length)
   - Estimated: **150 words per minute** (average speaking speed)
   - Conversion: **1.3 tokens per word** (English text average)
   - For 1 minute: 150 words × 1.3 = **~195 tokens**

**Total Input Tokens = 50 + 800 + 195 = ~1,045 tokens**

#### B. Output Tokens (what Gemini sends back)

The response is a structured JSON with:
- QA metrics (11 scores)
- Process flow analysis
- Business intelligence metrics
- Event detection (multiple events)
- Executive summary
- Key insights
- Action items

**Estimated: ~1,000 tokens** for the complete JSON response

---

### Step 3: Apply Gemini API Pricing

I looked up Google Gemini API pricing (as of 2025):

**For `gemini-1.5-flash`** (your default model per config.py):
- **Input**: $0.075 per million tokens
- **Output**: $0.30 per million tokens

**For `gemini-2.0-flash-exp`** (what's set in your config.py):
- **Input**: $0.075 per million tokens (experimental, may vary)
- **Output**: $0.30 per million tokens

### Step 4: Calculate the Cost

For **1 minute of audio** using `gemini-1.5-flash`:

```
Input Cost  = (1,045 tokens / 1,000,000) × $0.075 = $0.000078
Output Cost = (1,000 tokens / 1,000,000) × $0.30  = $0.000300
--------------------------------------------------------------
Total Cost  = $0.000378 per minute
```

Or in simpler terms: **~$0.0004 per minute** = **~$0.024 per hour**

---

## Cost Breakdown Summary

| Component | Cost | Notes |
|-----------|------|-------|
| Whisper Transcription | **$0** | Runs locally on your machine |
| Gemini Analysis (Input) | **$0.000078** | For 1,045 input tokens |
| Gemini Analysis (Output) | **$0.000300** | For 1,000 output tokens |
| **TOTAL per minute** | **~$0.0004** | **Very inexpensive!** |

---

## Why It's So Cheap

1. **Transcription is free** (runs locally)
2. **Gemini Flash is cost-effective** ($0.075/$0.30 per million tokens)
3. **Small token count**: ~2,000 tokens total per minute
4. **Bulk discounts**: The cost per minute decreases as duration increases because the fixed prompt template tokens are amortized

---

## Assumptions & Variables

The calculation uses these **assumptions**:

1. **150 words/minute** - Average speaking speed
   - Fast speakers: ~180 words/min → slightly more tokens
   - Slow speakers: ~120 words/min → slightly fewer tokens

2. **1.3 tokens/word** - Average for English
   - Can vary based on vocabulary complexity

3. **~1,000 tokens output** - Estimated JSON size
   - Can vary based on:
     - Number of events detected
     - Length of summaries and insights
     - Complexity of analysis

4. **Fixed prompt template size** - ~800 tokens
   - This is constant regardless of audio length

---

## How to Verify/Refine

You can get **exact token counts** by:

1. **Check actual API responses**: The Gemini API response includes token usage metadata
2. **Use token counting tools**: Libraries like `tiktoken` or Gemini's built-in tokenizer
3. **Run test analyses**: Process a 1-minute file and check the actual token usage in the API response

The calculator (`cost_calculator.py`) provides estimates, but actual costs will vary slightly based on:
- Actual transcription length
- Speaking speed
- Complexity of the conversation
- Detailedness of the JSON response

---

## Try It Yourself

Run the cost calculator:
```bash
python cost_calculator.py
```

This will show:
- Cost for 1 minute
- Comparison across different Gemini models
- Cost scaling for different durations

You can also modify the constants in `cost_calculator.py` to match your actual usage patterns!

