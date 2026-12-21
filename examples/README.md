# 예제 목소리

`han_new_voice.json`은 녹음 복제가 아니라, Supertonic VoiceLab으로
기존 프리셋을 섞어 만든 새 목소리입니다.

레시피:

```bash
python -m voicelab.mix \
  --base M1 --target M4 --t 0.6 \
  --set mix_deep=2 mix_age=1 \
  --out han_new_voice.json
```

아래 명령으로 한국어 샘플을 합성할 수 있습니다.

> "안녕하세요. 프리셋을 섞어 새로 만든 목소리입니다. 오늘도 좋은 하루 보내세요."

사용법:

```bash
python synthesize.py --voice-json examples/han_new_voice.json --validate-only
python synthesize.py --voice-json examples/han_new_voice.json \
  --text "안녕하세요. 새로 만든 목소리입니다." --lang ko -o output.wav
```

이 JSON은 Supertonic 3 프리셋 스타일의 파생물이므로,
모델 가중치의 OpenRAIL-M 사용 제한이 적용될 수 있습니다.
개인 목소리 JSON은 이 폴더가 아니라 `voices/`에 넣으세요.
`voices/*.json`은 `.gitignore`로 커밋에서 제외됩니다.
