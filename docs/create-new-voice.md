# 새로운 목소리 만들기

녹음 없이 기존 프리셋을 섞어 새로운 Supertonic 3 목소리를 만드는 방법입니다.
특정 사람을 복제하는 방식이 아니므로 GPU가 필요 없고 CPU에서 실행할 수 있습니다.

## 원리

Supertonic 3에는 `M1`~`M5`, `F1`~`F5` 열 개의 프리셋 목소리가 있습니다.
각 목소리는 `style_ttl`과 `style_dp` 텐서로 표현되므로,
프리셋 사이를 보간하거나 특성 방향 벡터를 더하면 새로운 목소리 JSON을 만들 수 있습니다.

비공식 도구인 Supertonic VoiceLab은 이 방식을 패널과 CLI로 제공합니다.
gender, speed, age, arousal, deep, silky, singsong, shrill 같은 슬라이더를
측정된 안전 범위 안에서 조정할 수 있습니다.

## 패널로 만들기

```bash
pip install supertonic numpy soundfile
git clone https://github.com/franciscocarloserra/supertonic-voicelab.git
cd supertonic-voicelab
python panel/server.py
# 브라우저에서 http://localhost:7894 열기
```

1. **random voice**를 눌러 새 목소리를 생성하고 들어봅니다.
2. 기준 목소리와 섞을 목소리를 골라 비율을 조정합니다.
3. 슬라이더로 나이, 깊이, 속도 같은 특성을 다듬습니다.
4. 마음에 들면 **download pack**으로 JSON을 내려받습니다.

이미 만들어진 무료 보이스팩 40개도 저장소에서 받을 수 있습니다.

## CLI로 만들기

```bash
python -m voicelab.mix \
  --base M1 --target M4 --t 0.6 \
  --set mix_deep=2 mix_age=1 \
  --out my_voice.json
```

- `--base`: 기준 프리셋
- `--target`: 섞을 프리셋
- `--t`: 섞는 비율. 0이면 기준, 1이면 대상에 가까워집니다.
- `--set`: 슬라이더 값. 예: `gender=-1`, `mix_age=2`, `mix_deep=2`

이 저장소의 `examples/han_new_voice.json`은 위 레시피로 만든 예제입니다.

## 만든 JSON 사용하기

```bash
python synthesize.py --voice-json my_voice.json --validate-only

python synthesize.py --voice-json my_voice.json \
  --text "안녕하세요. 새로 만든 목소리입니다." \
  --lang ko -o output.wav
```

연동 방법은 [integration.md](integration.md)를 보세요.

## 주의사항

- 프리셋을 섞은 목소리는 특정 실존 인물의 복제가 아닙니다.
- 슬라이더를 안전 범위 밖으로 밀면 발음이 깨질 수 있습니다.
- 보이스팩과 파생 스타일에는 Supertonic 모델의 OpenRAIL-M 사용 제한이 적용될 수 있습니다.
- 상업적 사용 전에는 모델과 도구 각각의 라이선스를 확인하세요.
