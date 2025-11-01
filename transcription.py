"""Audio transcription module using OpenAI Whisper."""

import whisper
import os
from typing import Tuple, Optional
from config import Config


class AudioTranscriber:
    """Handles audio-to-text transcription using Whisper."""
    
    def __init__(self, model_size: str = None):
        """
        Initialize the transcriber.
        
        Args:
            model_size: Whisper model size (tiny, base, small, medium, large)
                       If None, uses the value from Config.
        """
        self.model_size = model_size or Config.WHISPER_MODEL_SIZE
        self.model = None
        print(f"Initializing Whisper model: {self.model_size}")
    
    def _load_model(self):
        """Lazy load the Whisper model."""
        if self.model is None:
            print(f"Loading Whisper model '{self.model_size}'... This may take a moment.")
            self.model = whisper.load_model(self.model_size)
            print("Model loaded successfully!")
    
    def transcribe(self, audio_file_path: str, language: str = "en") -> Tuple[str, dict]:
        """
        Transcribe an audio file to text.
        
        Args:
            audio_file_path: Path to the audio file
            language: Language code (default: "en" for English)
        
        Returns:
            Tuple of (transcription_text, metadata_dict)
        
        Raises:
            FileNotFoundError: If audio file doesn't exist
            Exception: If transcription fails
        """
        if not os.path.exists(audio_file_path):
            raise FileNotFoundError(f"Audio file not found: {audio_file_path}")
        
        # Load model if not already loaded
        self._load_model()
        
        print(f"Transcribing audio file: {audio_file_path}")
        
        try:
            # Transcribe with Whisper
            result = self.model.transcribe(
                audio_file_path,
                language=language,
                verbose=False
            )
            
            transcription = result["text"].strip()
            
            # Extract metadata
            metadata = {
                "language": result.get("language", language),
                "duration": result.get("duration"),
                "segments": len(result.get("segments", [])),
            }
            
            print(f"Transcription complete! Duration: {metadata.get('duration', 'N/A')}s")
            
            return transcription, metadata
            
        except Exception as e:
            raise Exception(f"Transcription failed: {str(e)}")
    
    def transcribe_with_timestamps(self, audio_file_path: str, language: str = "en") -> dict:
        """
        Transcribe an audio file with detailed timestamps for each segment.
        
        Args:
            audio_file_path: Path to the audio file
            language: Language code (default: "en" for English)
        
        Returns:
            Dictionary with full transcription and timestamped segments
        """
        if not os.path.exists(audio_file_path):
            raise FileNotFoundError(f"Audio file not found: {audio_file_path}")
        
        self._load_model()
        
        print(f"Transcribing with timestamps: {audio_file_path}")
        
        try:
            result = self.model.transcribe(
                audio_file_path,
                language=language,
                verbose=False
            )
            
            # Format segments with timestamps
            segments = []
            for segment in result.get("segments", []):
                segments.append({
                    "start": segment["start"],
                    "end": segment["end"],
                    "text": segment["text"].strip()
                })
            
            return {
                "full_text": result["text"].strip(),
                "segments": segments,
                "language": result.get("language", language),
                "duration": result.get("duration")
            }
            
        except Exception as e:
            raise Exception(f"Transcription with timestamps failed: {str(e)}")


def transcribe_audio_file(audio_file_path: str, model_size: str = None) -> Tuple[str, dict]:
    """
    Convenience function to transcribe an audio file.
    
    Args:
        audio_file_path: Path to the audio file
        model_size: Whisper model size (optional)
    
    Returns:
        Tuple of (transcription_text, metadata_dict)
    """
    transcriber = AudioTranscriber(model_size=model_size)
    return transcriber.transcribe(audio_file_path)

