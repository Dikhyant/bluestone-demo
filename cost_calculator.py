"""
Cost Calculator for Audio Analysis

Calculates the estimated cost to analyze 1 minute of audio using:
- Whisper (local transcription - FREE)
- Google Gemini API (for analysis)
"""

# Gemini API Pricing (as of 2025 - verify at https://ai.google.dev/pricing)
# Note: Pricing may vary by model, region, and time. Always verify current pricing.
# Source: https://ai.google.dev/pricing
GEMINI_PRICING = {
    "gemini-2.0-flash-exp": {
        "input_per_million_tokens": 0.075,  # $0.075 per million input tokens (experimental, pricing may change)
        "output_per_million_tokens": 0.30,   # $0.30 per million output tokens
        "note": "Experimental model - verify current pricing"
    },
    "gemini-1.5-flash": {
        "input_per_million_tokens": 0.075,  # $0.075 per million input tokens
        "output_per_million_tokens": 0.30,   # $0.30 per million output tokens
        "note": "Standard pricing"
    },
    "gemini-1.5-pro": {
        "input_per_million_tokens": 1.25,    # $1.25 per million input tokens (or $2.50 depending on tier)
        "output_per_million_tokens": 5.00,   # $5.00 per million output tokens (or $10.00 depending on tier)
        "note": "Higher quality, more expensive"
    },
    "gemini-1.5-flash-8b": {
        "input_per_million_tokens": 0.0375, # $0.0375 per million input tokens (if available)
        "output_per_million_tokens": 0.15,   # $0.15 per million output tokens
        "note": "Smaller, cheaper model"
    }
}

# Estimation constants
WORDS_PER_MINUTE_SPEECH = 150  # Average speaking speed (words per minute)
TOKENS_PER_WORD = 1.3  # Average tokens per word for English text

# Token counts for fixed prompts
SYSTEM_CONTEXT_TOKENS = 50  # Approximate tokens in system context
PROMPT_TEMPLATE_TOKENS = 800  # Approximate tokens in prompt template (without transcription)
JSON_OUTPUT_TOKENS = 1000  # Approximate tokens in JSON response


def estimate_transcription_tokens(audio_minutes: float) -> int:
    """
    Estimate tokens for transcription text.
    
    Args:
        audio_minutes: Duration of audio in minutes
    
    Returns:
        Estimated number of tokens
    """
    words = WORDS_PER_MINUTE_SPEECH * audio_minutes
    tokens = int(words * TOKENS_PER_WORD)
    return tokens


def calculate_analysis_cost(
    audio_minutes: float,
    model_name: str = "gemini-1.5-flash",
    use_gemini_20_flash: bool = False
) -> dict:
    """
    Calculate the cost to analyze audio of given duration.
    
    Args:
        audio_minutes: Duration of audio in minutes
        model_name: Gemini model to use
        use_gemini_20_flash: If True, use gemini-2.0-flash-exp (often free)
    
    Returns:
        Dictionary with cost breakdown
    """
    # Determine model
    if use_gemini_20_flash:
        model_name = "gemini-2.0-flash-exp"
    
    if model_name not in GEMINI_PRICING:
        model_name = "gemini-1.5-flash"
        print(f"Warning: Unknown model, using {model_name}")
    
    pricing = GEMINI_PRICING[model_name]
    
    # Calculate tokens
    transcription_tokens = estimate_transcription_tokens(audio_minutes)
    input_tokens = SYSTEM_CONTEXT_TOKENS + PROMPT_TEMPLATE_TOKENS + transcription_tokens
    output_tokens = JSON_OUTPUT_TOKENS
    
    total_input_tokens = input_tokens
    total_output_tokens = output_tokens
    
    # Calculate costs
    input_cost = (total_input_tokens / 1_000_000) * pricing["input_per_million_tokens"]
    output_cost = (total_output_tokens / 1_000_000) * pricing["output_per_million_tokens"]
    total_cost = input_cost + output_cost
    
    # Whisper is free (runs locally)
    whisper_cost = 0.0
    
    return {
        "audio_minutes": audio_minutes,
        "model": model_name,
        "whisper_transcription": {
            "cost": whisper_cost,
            "note": "FREE - runs locally"
        },
        "gemini_analysis": {
            "input_tokens": total_input_tokens,
            "output_tokens": total_output_tokens,
            "input_cost": input_cost,
            "output_cost": output_cost,
            "total_cost": total_cost,
            "pricing": pricing
        },
        "total_cost": whisper_cost + total_cost,
        "cost_per_minute": (whisper_cost + total_cost) / audio_minutes if audio_minutes > 0 else 0
    }


def print_cost_breakdown(cost_data: dict):
    """Print a formatted cost breakdown."""
    print("=" * 70)
    print(f"COST ANALYSIS FOR {cost_data['audio_minutes']} MINUTE(S) OF AUDIO")
    print("=" * 70)
    print(f"\nModel: {cost_data['model']}")
    print(f"\n{'Component':<30} {'Tokens':<15} {'Cost':<15}")
    print("-" * 70)
    
    # Whisper
    print(f"{'Whisper Transcription':<30} {'N/A':<15} ${cost_data['whisper_transcription']['cost']:.6f}")
    print(f"  └─ {cost_data['whisper_transcription']['note']}")
    
    # Gemini
    gemini = cost_data['gemini_analysis']
    print(f"\n{'Gemini Analysis':<30} {'':<15} ${gemini['total_cost']:.6f}")
    print(f"  ├─ Input Tokens: {gemini['input_tokens']:,}")
    print(f"  │   Cost: ${gemini['input_cost']:.6f}")
    print(f"  │   (${gemini['pricing']['input_per_million_tokens']:.4f} per million tokens)")
    print(f"  ├─ Output Tokens: {gemini['output_tokens']:,}")
    print(f"  │   Cost: ${gemini['output_cost']:.6f}")
    print(f"  │   (${gemini['pricing']['output_per_million_tokens']:.4f} per million tokens)")
    
    print("-" * 70)
    print(f"{'TOTAL COST':<30} {'':<15} ${cost_data['total_cost']:.6f}")
    print(f"{'Cost per minute':<30} {'':<15} ${cost_data['cost_per_minute']:.6f}")
    print("=" * 70)
    
    # Additional info
    print(f"\nNote: Token estimates are approximate. Actual costs may vary based on:")
    print("  - Actual speaking speed (words per minute)")
    print("  - Complexity of conversation")
    print("  - Length of JSON response")
    print(f"\nTo verify current Gemini pricing, visit: https://ai.google.dev/pricing")


if __name__ == "__main__":
    print("\n" + "=" * 70)
    print("AUDIO ANALYSIS COST CALCULATOR")
    print("=" * 70 + "\n")
    
    # Calculate for 1 minute
    print("\n1️⃣  COST FOR 1 MINUTE OF AUDIO:\n")
    cost_1min = calculate_analysis_cost(1.0, use_gemini_20_flash=True)
    print_cost_breakdown(cost_1min)
    
    # Calculate for different models
    print("\n\n2️⃣  COMPARISON BY MODEL (1 minute):\n")
    models = [
        ("gemini-2.0-flash-exp", True),
        ("gemini-1.5-flash", False),
        ("gemini-1.5-flash-8b", False),
        ("gemini-1.5-pro", False)
    ]
    
    print(f"{'Model':<25} {'Input Tokens':<15} {'Output Tokens':<15} {'Total Cost':<15}")
    print("-" * 70)
    
    for model_name, use_flash_exp in models:
        cost = calculate_analysis_cost(1.0, model_name=model_name, use_gemini_20_flash=use_flash_exp)
        gemini = cost['gemini_analysis']
        print(f"{model_name:<25} {gemini['input_tokens']:<15,} {gemini['output_tokens']:<15,} ${cost['total_cost']:.6f}")
    
    # Calculate for different durations
    print("\n\n3️⃣  COST SCALING BY DURATION (using gemini-1.5-flash):\n")
    durations = [1, 5, 10, 30, 60]  # minutes
    
    print(f"{'Duration (min)':<20} {'Total Cost':<20} {'Cost per minute':<20}")
    print("-" * 60)
    
    for duration in durations:
        cost = calculate_analysis_cost(duration, model_name="gemini-1.5-flash")
        print(f"{duration:<20} ${cost['total_cost']:<19.6f} ${cost['cost_per_minute']:<19.6f}")

