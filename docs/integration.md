# Supertonic 연동 가이드

Voice Builder, 복제 도구, VoiceLab 중 어디에서 만들었든
Supertonic 3용 `voice_style` JSON이면 같은 방법으로 연동합니다.

## 설치

```bash
pip install supertonic
```

첫 실행 때 모델 약 400MB가 `~/.cache/supertonic3/`에 다운로드됩니다.
내장 목소리는 `M1`~`M5`, `F1`~`F5`입니다.

## Python SDK

```python
from supertonic import TTS

tts = TTS(auto_download=True)

# 커스텀 목소리 JSON
style = tts.get_voice_style_from_path("voices/my_voice.json")

wav, duration = tts.synthesize(
    text="안녕하세요. 제 목소리로 만든 음성입니다.",
    voice_style=style,
    total_steps=8,      # 5(빠름) ~ 12(고품질), 기본 8
    speed=1.05,         # 0.7 ~ 2.0
    lang="ko",
)

tts.save_audio(wav, "output.wav")
```

내장 목소리는 이렇게 불러옵니다.

```python
style = tts.get_voice_style(voice_name="M1")
```

주요 파라미터:

- `total_steps`: 5~12, 기본값 8. 높을수록 품질 우선, 낮을수록 속도 우선
- `speed`: 0.7~2.0
- `lang`: 한국어는 `"ko"`, 영어는 `"en"`. Supertonic 3는 31개 언어와 `na` 폴백을 지원합니다.
- `max_chunk_length`: 긴 문장 분할 길이. 한국어는 자동 기준이 약 120자입니다.
- `silence_duration`: 청크 사이 무음 길이(초)

이 저장소의 `synthesize.py`가 위 흐름을 CLI로 감싼 예제입니다.

```bash
python synthesize.py --voice-json voices/my_voice.json --validate-only
python synthesize.py --voice-json voices/my_voice.json \
  --text "안녕하세요." --lang ko -o output.wav
python synthesize.py --builtin M1 --text "안녕하세요." --lang ko -o output.wav
```

## CLI

```bash
supertonic tts '안녕하세요. 제 목소리로 만든 음성입니다.' \
  --custom-style-path voices/my_voice.json \
  --lang ko \
  --steps 10 \
  -o output.wav
```

## HTTP 서버

다른 언어나 앱에서 호출할 때는 로컬 HTTP 서버를 띄웁니다.

```bash
pip install 'supertonic[serve]'
supertonic serve --host 127.0.0.1 --port 7788
```

목소리 JSON을 한 번 등록하면 파일명 앞부분이 목소리 이름이 됩니다.
예를 들어 `my_voice.json`은 `my_voice`로 등록됩니다.

```bash
curl -X POST http://127.0.0.1:7788/v1/styles/import \
  -F "file=@voices/my_voice.json"
```

이후에는 이름만 지정해 합성합니다.

```bash
curl -X POST http://127.0.0.1:7788/v1/tts \
  -H 'content-type: application/json' \
  -d '{
    "text": "안녕하세요. 제 목소리로 만든 음성입니다.",
    "voice": "my_voice",
    "lang": "ko",
    "steps": 8,
    "speed": 1.05,
    "response_format": "wav"
  }' \
  -o output.wav
```

- 등록된 목소리는 `~/.cache/supertonic3/custom_styles/`에 저장돼 재시작해도 유지됩니다.
- 같은 이름 재등록은 `409`가 반환됩니다. 덮어쓰려면 import URL에 `?overwrite=true`를 붙입니다.
- `M1`~`M5`, `F1`~`F5` 같은 내장 이름으로는 등록할 수 없습니다.
- `GET /v1/styles`로 등록된 목소리 목록을 확인할 수 있습니다.
- OpenAI TTS 형식 클라이언트는 `/v1/audio/speech` 엔드포인트도 사용할 수 있습니다.
- 서버를 외부에 노출할 때는 리버스 프록시와 인증을 앞에 두세요. 기본값은 루프백 전용입니다.

이 저장소의 `http_examples.sh`에 import와 합성 curl 예시가 들어 있습니다.

```bash
./http_examples.sh voices/my_voice.json
```

## 문제 해결

- **이상한 소리가 나거나 발음이 깨짐**: Supertonic 2용 JSON을 v3에 넣었을 가능성이 큽니다.
  `synthesize.py --validate-only`로 shape를 확인하세요.
- **JSON 파일을 못 찾음**: 경로와 파일명을 확인하세요. 개인 JSON은 `voices/`에 두는 것을 권장합니다.
- **HTTP 등록 시 409**: 같은 이름이 이미 있습니다. `?overwrite=true`를 붙이거나 파일명을 바꾸세요.
- **긴 문장이 불안정함**: 문장 단위로 나누거나 `max_chunk_length`를 조정하세요.
- **속도가 맞지 않음**: `speed` 파라미터를 조정하세요. 목소리 자체의 속도 특성은 `style_dp`에 들어 있습니다.
