# Bluestone Audio Analysis 🎙️💎

A comprehensive AI-powered tool for analyzing customer service calls from Bluestone, a premium jewelry retailer. This tool automatically transcribes audio recordings and performs in-depth analysis including quality assurance metrics, business intelligence insights, and event detection.

## Features

### 🎯 Core Capabilities

- **Audio Transcription**: Convert call recordings to text using OpenAI Whisper
- **AI-Powered Analysis**: Leverage Google Gemini Flash 2.5 for intelligent call analysis
- **Comprehensive Metrics**: Track 11 quality assurance dimensions
- **Business Intelligence**: Extract actionable insights about customer intent and sentiment
- **Event Detection**: Automatically identify critical events requiring attention
- **Process Flow Analysis**: Evaluate adherence to call handling procedures

### 📊 Analysis Dimensions

#### 1. Quality Assurance Metrics (Scored -100 to 100)
- Empathy
- Product Knowledge
- Professionalism and Tone
- Active Listening
- Problem Solving
- Upsell/Cross-sell Skill
- Handling Sales Objections
- Confidence
- Clarity of Speech
- Enthusiasm and Engagement
- Process Adherence

#### 2. Topic Distribution & Process Flow
**Call Topics:**
- Sales Inquiry, Product Inquiry, Pricing and Quotes
- Trial Inquiry, Competitor Comparison, Sales Follow-Up
- Order Status, New Order Placement, Return Request
- Support Request, Warranty Inquiry, Complaint
- General Inquiry, Discount Offer, Order Modification

**Flow Steps:**
- Opening Greeting, Identity Verification, Probe Customer Needs
- Offer Discount, Offer Alternative Solutions
- Closing Summary, State Call Purpose

#### 3. Business Intelligence Metrics
- Lead Interest Level
- Purchase Intent
- Brand Sentiment
- Churn Risk
- Upsell Opportunity
- Predicted Customer Satisfaction (CSAT)
- Competitor Mention Impact
- Follow-up Required
- Product/Service Complaint
- Price Sensitivity
- Lead Urgency

#### 4. Event Detection
- Customer Anger/Frustration
- Agent Behavior Issues
- Brand Sentiment Misrepresentation
- Escalation Requests/Threats
- Product Complaints
- Sales Signals
- Competitor Mentions (CaratLane, Kalyan Jewellers, Tanishq, etc.)
- Missed Sales Opportunities
- Positive Customer Feedback

## Installation

### Prerequisites

- Python 3.8 or higher
- FFmpeg (for audio processing)
- Google Gemini API key

### Step 1: Install FFmpeg

**Windows:**
```bash
# Using Chocolatey
choco install ffmpeg

# Or download from https://ffmpeg.org/download.html
```

**macOS:**
```bash
brew install ffmpeg
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install ffmpeg
```

### Step 2: Clone or Download the Project

```bash
git clone <repository-url>
cd bluestone-audio-analysis
```

### Step 3: Create Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure API Keys

Create a `.env` file in the project root:

```env
# Google Gemini API Key (Required)
GEMINI_API_KEY=your_gemini_api_key_here

# Whisper Model Size (Optional - default: base)
# Options: tiny, base, small, medium, large
WHISPER_MODEL_SIZE=base
```

**Get your Gemini API key:**
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a new API key
3. Copy it to your `.env` file

## Usage

### Web UI (Drag-and-Drop)

For a simple browser UI to upload an audio file and view analysis, see `WEB_QUICKSTART.md`.

Quick start:
```bash
pip install -r requirements.txt
uvicorn server:app --host 0.0.0.0 --port 8000 --reload
```
Open `http://localhost:8000/` in your browser.

### Command Line Interface

#### Single File Processing

Basic usage:
```bash
python main.py path/to/audio_file.wav
```

With options:
```bash
# Use a specific Whisper model
python main.py call.wav --model medium

# Custom output filename
python main.py call.wav --output my_analysis

# Skip JSON output
python main.py call.wav --no-json

# Skip readable report
python main.py call.wav --no-report
```

#### Batch Processing (Process All Audio Files)

Process all audio files from the `audio/` directory:
```bash
python process_audio_directory.py
```

This will:
- Find all audio files in the `audio/` directory
- Process each file automatically
- Generate individual reports for each file
- Create a batch summary with aggregate metrics

With options:
```bash
# Use a specific Whisper model
python process_audio_directory.py --model medium

# Use a custom directory
python process_audio_directory.py --directory my_audio_files

# Skip batch summary
python process_audio_directory.py --no-summary
```

**Workflow:**
1. Place all your audio files in the `audio/` directory
2. Run `python process_audio_directory.py`
3. Check `output/` folder for individual reports and batch summary

### Python API

#### Basic Example

```python
from main import BluestoneAudioAnalyzer

# Initialize the analyzer
analyzer = BluestoneAudioAnalyzer()

# Process an audio file
result = analyzer.process_audio_file("call.wav")

# Access results
print(f"QA Score: {result.qa_metrics.overall_qa_score}/100")
print(f"Purchase Intent: {result.business_intelligence.purchase_intent}/100")
print(f"Primary Topic: {result.process_flow.primary_topic}")
```

#### Advanced Example

```python
from main import BluestoneAudioAnalyzer

# Use a larger Whisper model for better accuracy
analyzer = BluestoneAudioAnalyzer(whisper_model_size="medium")

# Process with custom output
result = analyzer.process_audio_file(
    audio_file_path="customer_call.mp3",
    output_file="customer_123_analysis",
    save_json=True,
    save_readable=True
)

# Check for critical events
if result.event_detection.critical_events:
    print("⚠ CRITICAL EVENTS DETECTED:")
    for event in result.event_detection.critical_events:
        print(f"  - {event}")

# Check if follow-up is needed
if result.business_intelligence.follow_up_required:
    print("📞 Follow-up required")
    for action in result.action_items:
        print(f"  • {action}")

# Access detailed metrics
qa = result.qa_metrics
print(f"\nDetailed QA Scores:")
print(f"  Empathy: {qa.empathy}/100")
print(f"  Product Knowledge: {qa.product_knowledge}/100")
print(f"  Active Listening: {qa.active_listening}/100")
```

#### Batch Processing

**Option 1: Use the Batch Processing Script (Easiest)**
```bash
# Place audio files in the audio/ directory
python process_audio_directory.py
```

**Option 2: Python API**
```python
from process_audio_directory import BatchAudioProcessor

# Initialize processor
processor = BatchAudioProcessor(audio_dir="audio")

# Process all files and get summary
summary = processor.process_all()

print(f"Processed: {summary['processed_successfully']} files")
print(f"Average QA: {summary['average_qa_score']}")
```

**Option 3: Custom Loop**
```python
import os
from main import BluestoneAudioAnalyzer

analyzer = BluestoneAudioAnalyzer()

# Process all audio files in a directory
audio_dir = "audio/"
for filename in os.listdir(audio_dir):
    if filename.endswith((".wav", ".mp3", ".m4a")):
        audio_path = os.path.join(audio_dir, filename)
        result = analyzer.process_audio_file(audio_path)
        print(f"{filename}: QA Score = {result.qa_metrics.overall_qa_score}/100")
```

## Output Files

The tool generates two types of output files in the `output/` directory:

### 1. JSON File (`*_analysis.json`)
Complete structured data including all metrics, perfect for:
- Integration with other systems
- Data analysis and visualization
- Archival and record-keeping

### 2. Readable Report (`*_report.txt`)
Human-friendly formatted report including:
- Executive summary
- Key insights and action items
- Detailed metrics breakdown
- Event detection results
- Full transcription

## Supported Audio Formats

The tool supports various audio formats including:
- WAV, MP3, M4A
- FLAC, OGG
- Any format supported by FFmpeg

## Model Selection

### Whisper Models

| Model  | Size  | Speed    | Accuracy | Use Case |
|--------|-------|----------|----------|----------|
| tiny   | 39M   | Fastest  | Basic    | Quick tests |
| base   | 74M   | Fast     | Good     | **Recommended** |
| small  | 244M  | Medium   | Better   | Higher quality |
| medium | 769M  | Slow     | Great    | Best quality |
| large  | 1550M | Slowest  | Best     | Maximum accuracy |

**Recommendation:** Start with `base` for a good balance of speed and accuracy. Use `medium` or `large` for critical calls requiring highest accuracy.

## Architecture

```
bluestone-audio-analysis/
├── main.py                 # Main orchestration and CLI
├── transcription.py        # Audio-to-text conversion (Whisper)
├── analysis.py             # AI analysis (Gemini)
├── models.py               # Data models and schemas
├── prompts.py              # Analysis prompt templates
├── config.py               # Configuration management
├── example_usage.py        # Usage examples
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (create this)
└── output/                 # Generated reports (auto-created)
```

## Configuration

### Environment Variables

Create a `.env` file with:

```env
# Required
GEMINI_API_KEY=your_api_key_here

# Optional
WHISPER_MODEL_SIZE=base  # tiny, base, small, medium, large
```

### Code Configuration

Modify `config.py` to customize:
- Gemini model version
- Output directory
- Default settings

## Troubleshooting

### Common Issues

**1. FFmpeg not found**
```
Error: ffmpeg not found
```
**Solution:** Install FFmpeg (see Installation section)

**2. API Key error**
```
Error: GEMINI_API_KEY not found
```
**Solution:** Create `.env` file with your Gemini API key

**3. Model download slow**
```
Downloading Whisper model...
```
**Solution:** This is normal for first run. Models are cached for future use.

**4. Out of memory**
```
RuntimeError: CUDA out of memory
```
**Solution:** Use a smaller Whisper model (`tiny` or `base`)

### Performance Tips

1. **Use GPU acceleration**: If you have NVIDIA GPU, install `torch` with CUDA support for faster processing
2. **Choose appropriate model**: Balance speed vs accuracy based on your needs
3. **Batch processing**: Process multiple files in one session to reuse loaded models
4. **Audio preprocessing**: Convert to WAV format beforehand for faster processing

## API Rate Limits

**Google Gemini API:**
- Free tier: 60 requests per minute
- Check [Google AI Studio](https://ai.google.dev/pricing) for current limits

**Tip:** For large batches, add delays between requests if needed.

## Examples

See `example_usage.py` for comprehensive examples including:
1. Basic usage
2. Custom model selection
3. Batch processing
4. Accessing specific data
5. Programmatic analysis and decision-making

Run examples:
```bash
python example_usage.py
```

## Data Privacy

**Important:** This tool processes sensitive customer data. Ensure:
- Secure storage of audio files and analysis results
- Compliance with data protection regulations (GDPR, etc.)
- Proper access controls
- Regular deletion of processed data per retention policies

## Contributing

Contributions are welcome! Areas for improvement:
- Additional analysis metrics
- Support for more languages
- Real-time processing
- Dashboard/visualization
- Integration with CRM systems

## License

[Specify your license here]

## Support

For issues, questions, or feature requests:
- Create an issue in the repository
- Contact: [your contact information]

## Acknowledgments

- OpenAI Whisper for audio transcription
- Google Gemini for AI-powered analysis
- Bluestone for the analysis framework requirements

---

**Built with ❤️ for better customer service analysis**

