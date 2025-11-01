import os
import shutil
import tempfile

from django.http import JsonResponse, HttpResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from config import Config
from transcription import AudioTranscriber
from analysis import CallAnalyzer


def index(request):
    return render(request, 'analysis_app/index.html')


@csrf_exempt
def analyze(request):
    if request.method != 'POST':
        return JsonResponse({'detail': 'Method not allowed'}, status=405)

    try:
        Config.validate()
    except Exception as e:
        return JsonResponse({'detail': str(e)}, status=500)

    # Accept multiple files sent under 'files'; fall back to single 'file'
    files = request.FILES.getlist('files') or ([] if request.FILES.get('file') is None else [request.FILES.get('file')])
    if not files:
        return JsonResponse({'detail': 'No file(s) provided'}, status=400)

    # Save all uploads to temporary files
    tmp_paths = []
    try:
        for f in files:
            name = f.name or 'upload.wav'
            _, ext = os.path.splitext(name)
            with tempfile.NamedTemporaryFile(delete=False, suffix=ext or '.wav') as tmp:
                tmp_path = tmp.name
                for chunk in f.chunks():
                    tmp.write(chunk)
                tmp_paths.append(tmp_path)
    except Exception as e:
        # Cleanup any files already written
        for p in tmp_paths:
            try:
                os.remove(p)
            except Exception:
                pass
        return JsonResponse({'detail': f'Failed to save upload(s): {e}'}, status=500)

    os.makedirs(Config.OUTPUT_DIR, exist_ok=True)

    try:
        # Transcribe each file with a single Whisper model instance
        transcriber = AudioTranscriber()
        concatenated_text = []
        total_duration = 0.0
        for path in tmp_paths:
            text, meta = transcriber.transcribe(path)
            if text:
                concatenated_text.append(text.strip())
            try:
                if meta and meta.get('duration'):
                    total_duration += float(meta['duration'])
            except Exception:
                pass

        full_transcription = "\n\n".join(concatenated_text).strip()
        if not full_transcription:
            return JsonResponse({'detail': 'Transcription resulted in empty text'}, status=500)

        # Analyze the combined transcription as a single conversation
        analyzer = CallAnalyzer()
        result = analyzer.analyze(
            transcription=full_transcription,
            audio_file='multiple_uploads',
            call_duration=total_duration or None,
        )
        return JsonResponse(result.model_dump())
    except Exception as e:
        return JsonResponse({'detail': str(e)}, status=500)
    finally:
        for p in tmp_paths:
            try:
                os.remove(p)
            except Exception:
                pass


