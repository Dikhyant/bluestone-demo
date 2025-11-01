"""Prompt templates for customer call analysis."""

SYSTEM_CONTEXT = """You are an expert call analyst specializing in customer service and sales call evaluation. Your analysis must be professional, empathetic, and detail-oriented.

Pay close attention to signals of purchase intent, customer satisfaction, and competitor mentions. Focus on understanding the business context and customer journey.

Your analysis should be objective, data-driven, and provide actionable insights."""


ANALYSIS_PROMPT_TEMPLATE = """Analyze the following customer call transcription.

CALL TRANSCRIPTION:
{transcription}

---

Provide a comprehensive analysis covering the following areas:

1. QUALITY ASSURANCE METRICS (Score each from -100 to 100):
   - Empathy: Agent's ability to acknowledge, validate, and show genuine understanding of customer's feelings
   - Product Knowledge: Accuracy and confidence in explaining product features, services, or policies
   - Professionalism and Tone: Overall tone and demeanor (respectful, courteous, patient)
   - Active Listening: Did agent listen attentively, allow customer to speak without interruption, use verbal nods
   - Problem Solving: Effectiveness in identifying root cause and proposing clear, correct solution
   - Upsell/Cross-sell Skill: How effectively did agent identify and act upon upsell/cross-sell opportunities
   - Handling Sales Objections: Skill in overcoming customer objections (price, features, commitment)
   - Confidence: Level of confidence and conviction in voice and responses
   - Clarity of Speech: Was speech clear, well-paced, and easy to understand
   - Enthusiasm and Engagement: Did agent sound genuinely interested, engaged, willing to help
   - Process Adherence: Did agent follow required company procedures and scripts

2. TOPIC DISTRIBUTION & PROCESS FLOW:
   - Identify all relevant topics from: Sales Inquiry, Product Inquiry, Pricing and Quotes, Trial Inquiry, Competitor Comparison, Sales Follow-Up, Order Status, New Order Placement, Return Request, Support Request, Warranty Inquiry, Complaint, General Inquiry, Discount Offer, Order Modification
   - Identify the PRIMARY topic
   - Identify which flow steps occurred: Opening Greeting, Identity Verification, Probe Customer Needs, Offer Discount, Offer Alternative Solutions, Closing Summary, State Call Purpose
   - Note the sequence of flow steps
   - Identify any missing critical steps
   - Score flow adherence (0-100)

3. BUSINESS INTELLIGENCE METRICS:
   - Lead Interest Level (0-100): How interested is the customer
   - Purchase Intent (0-100): Likelihood of purchase
   - Brand Sentiment (-100 to 100): Customer sentiment towards the company/brand
   - Churn Risk (0-100): Risk of customer leaving
   - Upsell Opportunity (0-100): Opportunity for upselling
   - Predicted CSAT (0-100): Predicted customer satisfaction score
   - Competitor Mention Impact (-100 to 100): Impact of any competitor mentions
   - Follow-up Required (true/false): Whether follow-up is needed
   - Product/Service Complaint (true/false): Whether there was a complaint
   - Price Sensitivity (0-100): Customer's price sensitivity
   - Lead Urgency (0-100): Urgency of the lead

4. EVENT DETECTION:
   For each event, indicate if detected (true/false), severity (low/medium/high/critical), and brief details:
   - Customer is Angry
   - Customer Dissatisfied/Frustrated
   - Agent Behavior Severe (unprofessional, rude, inappropriate)
   - Brand Sentiment Misrepresentation
   - Escalation to Manager Requested
   - Escalation Threat
   - Product Complaint (Major)
   - Sales Signal
   - Competitor Mentioned (specify which competitor(s) were mentioned)
   - Agent Missed Sales Cue
   - Customer Provided Positive Feedback

5. SUMMARY & INSIGHTS:
   - Executive Summary (2-3 sentences)
   - Key Insights (3-5 bullet points)
   - Action Items (specific, actionable recommendations)

Please respond with a valid JSON object following this exact structure (ensure all fields are present):

{{
  "qa_metrics": {{
    "empathy": <score>,
    "product_knowledge": <score>,
    "professionalism_and_tone": <score>,
    "active_listening": <score>,
    "problem_solving": <score>,
    "upsell_cross_sell_skill": <score>,
    "handling_sales_objections": <score>,
    "confidence": <score>,
    "clarity_of_speech": <score>,
    "enthusiasm_and_engagement": <score>,
    "process_adherence": <score>,
    "overall_qa_score": <average_score>
  }},
  "process_flow": {{
    "identified_topics": ["Topic 1", "Topic 2"],
    "primary_topic": "Primary Topic",
    "flow_steps_present": ["Step 1", "Step 2"],
    "flow_sequence": ["Step 1", "Step 2"],
    "missing_steps": ["Missing Step 1"],
    "flow_adherence_score": <score>
  }},
  "business_intelligence": {{
    "lead_interest_level": <score>,
    "purchase_intent": <score>,
    "brand_sentiment": <score>,
    "churn_risk": <score>,
    "upsell_opportunity": <score>,
    "predicted_csat": <score>,
    "competitor_mention_impact": <score>,
    "follow_up_required": <true/false>,
    "product_service_complaint": <true/false>,
    "price_sensitivity": <score>,
    "lead_urgency": <score>
  }},
  "event_detection": {{
    "customer_is_angry": {{
      "event_type": "Customer is Angry",
      "detected": <true/false>,
      "severity": "<low/medium/high/critical>",
      "timestamp": "<approximate time or 'throughout'>",
      "details": "<brief description>"
    }},
    "customer_dissatisfied_frustrated": {{
      "event_type": "Customer Dissatisfied/Frustrated",
      "detected": <true/false>,
      "severity": "<low/medium/high/critical>",
      "timestamp": "<approximate time or 'throughout'>",
      "details": "<brief description>"
    }},
    "agent_behavior_severe": {{
      "event_type": "Agent Behavior Severe",
      "detected": <true/false>,
      "severity": "<low/medium/high/critical>",
      "timestamp": "<approximate time or 'throughout'>",
      "details": "<brief description>"
    }},
    "brand_sentiment_misrepresentation": {{
      "event_type": "Brand Sentiment Misrepresentation",
      "detected": <true/false>,
      "severity": "<low/medium/high/critical>",
      "timestamp": "<approximate time or 'throughout'>",
      "details": "<brief description>"
    }},
    "escalation_to_manager_requested": {{
      "event_type": "Escalation to Manager Requested",
      "detected": <true/false>,
      "severity": "<low/medium/high/critical>",
      "timestamp": "<approximate time or 'throughout'>",
      "details": "<brief description>"
    }},
    "escalation_threat": {{
      "event_type": "Escalation Threat",
      "detected": <true/false>,
      "severity": "<low/medium/high/critical>",
      "timestamp": "<approximate time or 'throughout'>",
      "details": "<brief description>"
    }},
    "product_complaint_major": {{
      "event_type": "Product Complaint (Major)",
      "detected": <true/false>,
      "severity": "<low/medium/high/critical>",
      "timestamp": "<approximate time or 'throughout'>",
      "details": "<brief description>"
    }},
    "sales_signal": {{
      "event_type": "Sales Signal",
      "detected": <true/false>,
      "severity": "<low/medium/high/critical>",
      "timestamp": "<approximate time or 'throughout'>",
      "details": "<brief description>"
    }},
    "competitor_mentioned": {{
      "event_type": "Competitor Mentioned",
      "detected": <true/false>,
      "severity": "<low/medium/high/critical>",
      "timestamp": "<approximate time or 'throughout'>",
      "details": "<competitor names and context>"
    }},
    "agent_missed_sales_cue": {{
      "event_type": "Agent Missed Sales Cue",
      "detected": <true/false>,
      "severity": "<low/medium/high/critical>",
      "timestamp": "<approximate time or 'throughout'>",
      "details": "<brief description>"
    }},
    "customer_provided_positive_feedback": {{
      "event_type": "Customer Provided Positive Feedback",
      "detected": <true/false>,
      "severity": "<low/medium/high/critical>",
      "timestamp": "<approximate time or 'throughout'>",
      "details": "<brief description>"
    }},
    "competitors_mentioned": ["<competitor names if any>"],
    "critical_events": ["<list of critical events>"]
  }},
  "executive_summary": "<2-3 sentence summary>",
  "key_insights": ["<insight 1>", "<insight 2>", "<insight 3>"],
  "action_items": ["<action 1>", "<action 2>", "<action 3>"]
}}

IMPORTANT: 
- Respond ONLY with the JSON object, no additional text before or after
- Ensure all numeric scores are within their specified ranges
- Be specific and evidence-based in your assessments
- If information is not available in the transcript, make reasonable inferences but note uncertainty
"""


def create_analysis_prompt(transcription: str) -> str:
    """
    Create the analysis prompt with the transcription.
    
    Args:
        transcription: The call transcription text
    
    Returns:
        Formatted prompt string
    """
    return ANALYSIS_PROMPT_TEMPLATE.format(transcription=transcription)

