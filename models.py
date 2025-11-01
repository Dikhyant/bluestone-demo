"""Data models for customer call analysis."""

from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
from enum import Enum


class CallTopic(str, Enum):
    """Possible call topics."""
    SALES_INQUIRY = "Sales Inquiry"
    PRODUCT_INQUIRY = "Product Inquiry"
    PRICING_AND_QUOTES = "Pricing and Quotes"
    TRIAL_INQUIRY = "Trial Inquiry"
    COMPETITOR_COMPARISON = "Competitor Comparison"
    SALES_FOLLOW_UP = "Sales Follow-Up"
    ORDER_STATUS = "Order Status"
    NEW_ORDER_PLACEMENT = "New Order Placement"
    RETURN_REQUEST = "Return Request"
    SUPPORT_REQUEST = "Support Request"
    WARRANTY_INQUIRY = "Warranty Inquiry"
    COMPLAINT = "Complaint"
    GENERAL_INQUIRY = "General Inquiry"
    DISCOUNT_OFFER = "Discount Offer"
    ORDER_MODIFICATION = "Order Modification"


class FlowStep(str, Enum):
    """Call flow steps."""
    OPENING_GREETING = "Opening Greeting"
    IDENTITY_VERIFICATION = "Identity Verification"
    PROBE_CUSTOMER_NEEDS = "Probe Customer Needs"
    OFFER_DISCOUNT = "Offer Discount"
    OFFER_ALTERNATIVE_SOLUTIONS = "Offer Alternative Solutions"
    CLOSING_SUMMARY = "Closing Summary"
    STATE_CALL_PURPOSE = "State Call Purpose"


class Competitor(str, Enum):
    """Known competitors."""
    # Add specific competitor names as needed for your business
    OTHER = "Other"


class QualityAssuranceMetrics(BaseModel):
    """Quality assurance metrics scored from -100 to 100."""
    empathy: int = Field(..., ge=-100, le=100, description="Agent's ability to acknowledge and validate customer feelings")
    product_knowledge: int = Field(..., ge=-100, le=100, description="Accuracy and confidence in explaining products")
    professionalism_and_tone: int = Field(..., ge=-100, le=100, description="Overall tone and demeanor")
    active_listening: int = Field(..., ge=-100, le=100, description="Attentiveness and use of verbal nods")
    problem_solving: int = Field(..., ge=-100, le=100, description="Effectiveness in identifying and solving issues")
    upsell_cross_sell_skill: int = Field(..., ge=-100, le=100, description="Ability to identify and act on upsell opportunities")
    handling_sales_objections: int = Field(..., ge=-100, le=100, description="Skill in overcoming objections")
    confidence: int = Field(..., ge=-100, le=100, description="Level of confidence in voice and responses")
    clarity_of_speech: int = Field(..., ge=-100, le=100, description="Clarity and pacing of speech")
    enthusiasm_and_engagement: int = Field(..., ge=-100, le=100, description="Interest and willingness to help")
    process_adherence: int = Field(..., ge=-100, le=100, description="Following company procedures and scripts")
    
    overall_qa_score: Optional[int] = Field(None, ge=-100, le=100, description="Calculated average QA score")


class ProcessFlowAnalysis(BaseModel):
    """Analysis of the call flow."""
    identified_topics: List[CallTopic] = Field(..., description="All topics discussed in the call")
    primary_topic: CallTopic = Field(..., description="Main topic of the call")
    flow_steps_present: List[FlowStep] = Field(..., description="Flow steps that occurred in the call")
    flow_sequence: List[FlowStep] = Field(..., description="Sequence of flow steps")
    missing_steps: List[FlowStep] = Field(default_factory=list, description="Expected steps that were missing")
    flow_adherence_score: int = Field(..., ge=0, le=100, description="How well the call followed expected flow")


class BusinessIntelligenceMetrics(BaseModel):
    """Business intelligence parameters."""
    lead_interest_level: int = Field(..., ge=0, le=100, description="Customer's interest level")
    purchase_intent: int = Field(..., ge=0, le=100, description="Likelihood of purchase")
    brand_sentiment: int = Field(..., ge=-100, le=100, description="Customer sentiment towards the company/brand")
    churn_risk: int = Field(..., ge=0, le=100, description="Risk of customer leaving")
    upsell_opportunity: int = Field(..., ge=0, le=100, description="Opportunity for upselling")
    predicted_csat: int = Field(..., ge=0, le=100, description="Predicted customer satisfaction score")
    competitor_mention_impact: int = Field(..., ge=-100, le=100, description="Impact of competitor mentions")
    follow_up_required: bool = Field(..., description="Whether follow-up is needed")
    product_service_complaint: bool = Field(..., description="Whether there was a complaint")
    price_sensitivity: int = Field(..., ge=0, le=100, description="Customer's price sensitivity")
    lead_urgency: int = Field(..., ge=0, le=100, description="Urgency of the lead")


class DetectedEvent(BaseModel):
    """Individual event detection."""
    event_type: str = Field(..., description="Type of event detected")
    detected: bool = Field(..., description="Whether the event was detected")
    severity: Optional[str] = Field(None, description="Severity level (low, medium, high, critical)")
    timestamp: Optional[str] = Field(None, description="When in the call this occurred")
    details: Optional[str] = Field(None, description="Additional context about the event")


class EventDetection(BaseModel):
    """Event detection results."""
    customer_is_angry: DetectedEvent
    customer_dissatisfied_frustrated: DetectedEvent
    agent_behavior_severe: DetectedEvent
    brand_sentiment_misrepresentation: DetectedEvent
    escalation_to_manager_requested: DetectedEvent
    escalation_threat: DetectedEvent
    product_complaint_major: DetectedEvent
    sales_signal: DetectedEvent
    competitor_mentioned: DetectedEvent
    agent_missed_sales_cue: DetectedEvent
    customer_provided_positive_feedback: DetectedEvent
    
    competitors_mentioned: List[Competitor] = Field(default_factory=list, description="List of competitors mentioned")
    critical_events: List[str] = Field(default_factory=list, description="List of critical events requiring immediate attention")


class CallAnalysisResult(BaseModel):
    """Complete call analysis result."""
    audio_file: str = Field(..., description="Path to the audio file")
    transcription: str = Field(..., description="Full transcription of the call")
    
    # Analysis results
    qa_metrics: QualityAssuranceMetrics
    process_flow: ProcessFlowAnalysis
    business_intelligence: BusinessIntelligenceMetrics
    event_detection: EventDetection
    
    # Summary
    executive_summary: str = Field(..., description="Brief summary of the call")
    key_insights: List[str] = Field(default_factory=list, description="Key insights from the analysis")
    action_items: List[str] = Field(default_factory=list, description="Recommended action items")
    
    # Metadata
    call_duration: Optional[float] = Field(None, description="Duration of the call in seconds")
    analysis_timestamp: Optional[str] = Field(None, description="When the analysis was performed")

