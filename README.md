# Supertonic 목소리 가이드

Supertonic 3에서 커스텀 목소리를 만들고 사용하는 방법을 정리한 저장소입니다.

> **중요:** Supertone의 Voice Builder는 2026년 8월 31일 종료됐습니다.
> 종료 전에 내려받은 Voice Builder JSON은 계속 사용할 수 있지만,
> 지금은 Voice Builder에서 새 목소리를 만들 수 없습니다.
> JSON이 없다면 아래의 복제 또는 새 목소리 제작 방법을 사용하세요.

## 어떤 방법을 써야 하나요?

| 상황 | 방법 | 문서 |
|---|---|---|
| Voice Builder JSON이 이미 있음 | JSON을 Supertonic에 바로 연동 | [연동 가이드](docs/integration.md) |
| 내 목소리를 복제하고 싶음 | 녹음에서 스타일 임베딩 추출 | [목소리 복제](docs/clone-voice.md) |
| GPU가 없는데 복제하고 싶음 | Google Colab T4 GPU로 학습 | [Colab 가이드](docs/colab.md) |
| 새로운 캐릭터 목소리가 필요함 | 프리셋을 섞어 새 JSON 제작 | [새 목소리 만들기](docs/create-new-voice.md) |
| Voice Builder가 어떻게 동작했는지 궁금함 | 종료 전 방식과 JSON 구조 | [Voice Builder 정리](docs/voice-builder.md) |

## 빠른 시작

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

첫 합성 때 Supertonic 3 모델 약 400MB가 `~/.cache/supertonic3/`에 다운로드됩니다.

### 내장 목소리로 테스트

```bash
python synthesize.py --builtin M1 \
  --text "안녕하세요." --lang ko -o output.wav
```

### 커스텀 JSON 검증과 합성

개인 목소리 JSON은 `voices/`에 넣으세요. 이 폴더의 JSON은 `.gitignore`로 제외됩니다.

```bash
python synthesize.py --voice-json voices/my_voice.json --validate-only

python synthesize.py --voice-json voices/my_voice.json \
  --text "안녕하세요. 제 목소리로 만든 음성입니다." \
  --lang ko -o output.wav
```

### 예제 목소리

프리셋을 섞어 만든 예제 JSON이 `examples/`에 있습니다.

```bash
python synthesize.py --voice-json examples/han_new_voice.json \
  --text "안녕하세요. 새로 만든 목소리입니다." --lang ko -o output.wav
```

레시피와 주의사항은 [examples/README.md](examples/README.md)를 보세요.

## 핵심 개념

Supertonic의 목소리는 모델 가중치가 아니라 작은 `voice_style` JSON으로 표현됩니다.
Supertonic 3 기준 주요 텐서는 다음과 같습니다.

- `style_ttl`: `[1, 50, 256]` — 음색 등 목소리 특성
- `style_dp`: `[1, 8, 16]` — 발화 속도와 타이밍 특성

그래서 커스텀 목소리를 만드는 일은 결국 이 JSON을 만드는 일입니다.
한 번 만든 JSON은 원본 녹음 없이 오프라인 합성에 사용할 수 있습니다.

## 주의사항

- Supertonic 3에는 Supertonic 3용 JSON만 사용하세요. v2와 v3는 호환되지 않습니다.
- 본인 목소리이거나 명시적 동의를 받은 목소리만 복제하세요.
- 개인 목소리 JSON은 음성 프로필입니다. 공개 저장소에 올리지 마세요.
- 모델 가중치와 그 파생 음성 스타일에는 OpenRAIL-M 사용 제한이 적용될 수 있습니다.
- 합성 음성을 배포할 때는 AI 생성 음성임을 표시하는 것이 좋습니다.

## 참고 자료

- [Supertonic Python 패키지](https://pypi.org/project/supertonic/1.3.1/)
- [supertonic_embeddings_trainer](https://github.com/Saganaki22/supertonic_embeddings_trainer)
- [supertonic.embed](https://github.com/kdrkdrkdr/supertonic.embed)
- [Supertonic VoiceLab](https://github.com/franciscocarloserra/supertonic-voicelab)
- [SuperClonica 음성 복제 가이드](https://superclonica.com/en/guides/voice-cloning)

이 저장소의 설명과 코드는 2026년 12월 21일 기준으로 정리했습니다.
비공식 도구와 서비스의 상태, 가격, 요구사항은 바뀔 수 있습니다.
