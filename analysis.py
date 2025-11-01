"""Call analysis module using Google Gemini."""

import json
import google.generativeai as genai
from typing import Dict, Any
from datetime import datetime

from config import Config
from models import CallAnalysisResult, QualityAssuranceMetrics, ProcessFlowAnalysis, BusinessIntelligenceMetrics, EventDetection, DetectedEvent, CallTopic, FlowStep, Competitor
from prompts import create_analysis_prompt, SYSTEM_CONTEXT


class CallAnalyzer:
    """Analyzes call transcriptions using Google Gemini."""
    
    def __init__(self, api_key: str = None):
        """
        Initialize the analyzer.
        
        Args:
            api_key: Google Gemini API key. If None, uses Config.GEMINI_API_KEY
        """
        self.api_key = api_key or Config.GEMINI_API_KEY
        if not self.api_key:
            raise ValueError("Gemini API key is required")
        
        # Configure Gemini
        genai.configure(api_key=self.api_key)
        
        # Initialize model
        self.model = genai.GenerativeModel(
            model_name=Config.GEMINI_MODEL,
            generation_config={
                "temperature": 0.2,  # Lower temperature for more consistent analysis
                "top_p": 0.8,
                "top_k": 40,
            }
        )
        
        print(f"Gemini analyzer initialized with model: {Config.GEMINI_MODEL}")
    
    def analyze(self, transcription: str, audio_file: str = "", call_duration: float = None) -> CallAnalysisResult:
        """
        Analyze a call transcription.
        
        Args:
            transcription: The call transcription text
            audio_file: Path to the original audio file (for metadata)
            call_duration: Duration of the call in seconds (optional)
        
        Returns:
            CallAnalysisResult with complete analysis
        
        Raises:
            Exception: If analysis fails
        """
        print("Analyzing call transcription with Gemini...")
        
        try:
            # Create the prompt
            prompt = create_analysis_prompt(transcription)
            
            # Generate analysis
            response = self.model.generate_content(
                [SYSTEM_CONTEXT, prompt]
            )
            
            # Extract JSON from response
            response_text = response.text.strip()
            
            # Clean up response if it has markdown code blocks
            if response_text.startswith("```json"):
                response_text = response_text[7:]  # Remove ```json
            if response_text.startswith("```"):
                response_text = response_text[3:]  # Remove ```
            if response_text.endswith("```"):
                response_text = response_text[:-3]  # Remove trailing ```
            
            response_text = response_text.strip()
            
            # Parse JSON response
            analysis_data = json.loads(response_text)
            
            # Build the result
            result = self._build_result(
                analysis_data=analysis_data,
                transcription=transcription,
                audio_file=audio_file,
                call_duration=call_duration
            )
            
            print("Analysis complete!")
            return result
            
        except json.JSONDecodeError as e:
            raise Exception(f"Failed to parse Gemini response as JSON: {str(e)}\nResponse: {response_text[:500]}")
        except Exception as e:
            raise Exception(f"Analysis failed: {str(e)}")
    
    def _build_result(
        self,
        analysis_data: Dict[str, Any],
        transcription: str,
        audio_file: str,
        call_duration: float
    ) -> CallAnalysisResult:
        """
        Build a CallAnalysisResult from the analysis data.
        
        Args:
            analysis_data: Parsed JSON response from Gemini
            transcription: Original transcription
            audio_file: Path to audio file
            call_duration: Call duration in seconds
        
        Returns:
            CallAnalysisResult object
        """
        # ---- Helpers to coerce enum values safely ----
        def coerce_enum(enum_cls, value, default=None):
            if value is None:
                return default
            # Accept enum member
            if isinstance(value, enum_cls):
                return value
            # Accept string case-insensitively; compare to enum values
            try:
                text = str(value).strip()
            except Exception:
                return default
            if text == "":
                return default
            # direct match
            for member in enum_cls:
                if text == member.value:
                    return member
            # case-insensitive match
            lower = text.lower()
            for member in enum_cls:
                if lower == member.value.lower():
                    return member
            # simple aliasing for common placeholders
            if enum_cls is CallTopic:
                if lower in {"n/a", "na", "none", "unknown", "other"}:
                    return CallTopic.GENERAL_INQUIRY
            if enum_cls is Competitor:
                return Competitor.OTHER
            return default

        def coerce_enum_list(enum_cls, values):
            if not isinstance(values, list):
                values = [] if values is None else [values]
            coerced = []
            for v in values:
                member = coerce_enum(enum_cls, v, default=None)
                if member is not None:
                    coerced.append(member)
            return coerced

        def clamp_int(val, min_val=0, max_val=100, default=None):
            try:
                i = int(val)
            except Exception:
                return default if default is not None else min_val
            return max(min_val, min(max_val, i))

        # Parse QA Metrics
        qa_data = analysis_data.get("qa_metrics", {})
        qa_metrics = QualityAssuranceMetrics(**qa_data)
        
        # Parse Process Flow
        flow_data = analysis_data.get("process_flow", {})
        identified_topics = coerce_enum_list(CallTopic, flow_data.get("identified_topics", []))
        if not identified_topics:
            identified_topics = [CallTopic.GENERAL_INQUIRY]
        primary_topic = coerce_enum(CallTopic, flow_data.get("primary_topic"), default=CallTopic.GENERAL_INQUIRY)
        flow_steps_present = coerce_enum_list(FlowStep, flow_data.get("flow_steps_present", []))
        flow_sequence = coerce_enum_list(FlowStep, flow_data.get("flow_sequence", []))
        missing_steps = coerce_enum_list(FlowStep, flow_data.get("missing_steps", []))
        flow_adherence_score = clamp_int(flow_data.get("flow_adherence_score", 0), 0, 100, default=0)
        process_flow = ProcessFlowAnalysis(
            identified_topics=identified_topics,
            primary_topic=primary_topic,
            flow_steps_present=flow_steps_present,
            flow_sequence=flow_sequence,
            missing_steps=missing_steps,
            flow_adherence_score=flow_adherence_score,
        )
        
        # Parse Business Intelligence
        bi_data = analysis_data.get("business_intelligence", {})
        business_intelligence = BusinessIntelligenceMetrics(**bi_data)
        
        # Parse Event Detection
        event_data = analysis_data.get("event_detection", {})
        event_detection = EventDetection(
            customer_is_angry=DetectedEvent(**event_data.get("customer_is_angry", {})),
            customer_dissatisfied_frustrated=DetectedEvent(**event_data.get("customer_dissatisfied_frustrated", {})),
            agent_behavior_severe=DetectedEvent(**event_data.get("agent_behavior_severe", {})),
            brand_sentiment_misrepresentation=DetectedEvent(**event_data.get("brand_sentiment_misrepresentation", {})),
            escalation_to_manager_requested=DetectedEvent(**event_data.get("escalation_to_manager_requested", {})),
            escalation_threat=DetectedEvent(**event_data.get("escalation_threat", {})),
            product_complaint_major=DetectedEvent(**event_data.get("product_complaint_major", {})),
            sales_signal=DetectedEvent(**event_data.get("sales_signal", {})),
            competitor_mentioned=DetectedEvent(**event_data.get("competitor_mentioned", {})),
            agent_missed_sales_cue=DetectedEvent(**event_data.get("agent_missed_sales_cue", {})),
            customer_provided_positive_feedback=DetectedEvent(**event_data.get("customer_provided_positive_feedback", {})),
            competitors_mentioned=coerce_enum_list(Competitor, event_data.get("competitors_mentioned", [])),
            critical_events=event_data.get("critical_events", [])
        )
        
        # Create the complete result
        result = CallAnalysisResult(
            audio_file=audio_file,
            transcription=transcription,
            qa_metrics=qa_metrics,
            process_flow=process_flow,
            business_intelligence=business_intelligence,
            event_detection=event_detection,
            executive_summary=analysis_data.get("executive_summary", ""),
            key_insights=analysis_data.get("key_insights", []),
            action_items=analysis_data.get("action_items", []),
            call_duration=call_duration,
            analysis_timestamp=datetime.now().isoformat()
        )
        
        return result


def analyze_call(transcription: str, audio_file: str = "", call_duration: float = None) -> CallAnalysisResult:
    """
    Convenience function to analyze a call transcription.
    
    Args:
        transcription: The call transcription text
        audio_file: Path to the original audio file (for metadata)
        call_duration: Duration of the call in seconds (optional)
    
    Returns:
        CallAnalysisResult with complete analysis
    """
    analyzer = CallAnalyzer()
    return analyzer.analyze(transcription, audio_file, call_duration)

