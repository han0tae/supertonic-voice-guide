# Voice Builder 정리

## 현재 상태

Voice Builder는 Supertone이 제공하던 호스팅 서비스로, 짧은 참조 음성에서
Supertonic용 커스텀 음성 프로필을 만들었습니다.

- 2026년 7월 23일: Play, API, Voice Builder의 신규 가입·결제 종료
- 2026년 8월 31일: Play, API, Voice Builder 종료

따라서 지금은 Voice Builder에서 새 목소리를 만들거나, 내려받지 않은 JSON을
복구할 수 없습니다. 종료 전에 내려받은 JSON은 로컬 Supertonic에서 계속 사용할 수 있습니다.

## 동작 방식

Voice Builder는 모델 전체를 다시 학습시키는 방식이 아니었습니다.

1. 사용자가 짧은 참조 음성을 녹음하거나 업로드합니다.
2. 서비스가 zero-shot 방식으로 음성 특성을 추출합니다.
3. Supertonic 2용과 Supertonic 3용 `voice_style` JSON을 버전별로 제공합니다.
4. 사용자는 JSON을 내려받아 로컬 Supertonic에 넣고 오프라인으로 합성합니다.

런타임에는 원본 참조 음성이 필요 없습니다. JSON 자체가 음성 프로필이므로
백업이 중요하고, 개인 목소리 JSON은 공개 저장소에 올리지 않는 것이 좋습니다.

## JSON 구조

Supertonic 3용 JSON의 주요 필드는 다음과 같습니다.

```json
{
  "style_ttl": {
    "dims": [1, 50, 256],
    "data": ["..."]
  },
  "style_dp": {
    "dims": [1, 8, 16],
    "data": ["..."]
  }
}
```

- `style_ttl` (`[1, 50, 256]`): 음색 등 목소리 특성
- `style_dp` (`[1, 8, 16]`): 발화 속도와 타이밍 특성

실제 `data`는 중첩 배열 형태로 저장됩니다.

## 버전 주의

Supertonic 2용 JSON과 Supertonic 3용 JSON은 스키마가 비슷해 보여도
스타일 공간이 다릅니다. Supertonic 3에는 반드시 Supertonic 3용 JSON을 사용하세요.

이 저장소의 검증 명령으로 shape를 먼저 확인할 수 있습니다.

```bash
python synthesize.py --voice-json voices/my_voice.json --validate-only
```

shape가 `[1, 50, 256]`, `[1, 8, 16]`이 아니면 v2용 export일 가능성을 의심하세요.

## JSON이 없을 때

- 내 목소리 복제: [clone-voice.md](clone-voice.md)
- 새 캐릭터 목소리 제작: [create-new-voice.md](create-new-voice.md)
- JSON 연동 방법: [integration.md](integration.md)
