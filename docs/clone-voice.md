# 목소리 복제하기

Voice Builder 없이 녹음에서 Supertonic 3용 `voice_style` JSON을 만드는 방법입니다.

> 본인 목소리이거나 명시적 동의를 받은 목소리만 복제하세요.
> 사칭, 사기, 괴롭힘, 음성 인증 우회에 사용하면 안 됩니다.

## 원리

공개된 Supertonic에는 참조 음성에서 스타일을 추출하는 공식 인코더가 포함돼 있지 않습니다.
비공식 도구들은 모델을 고정한 채, 생성 음성이 참조 음성과 비슷해지도록
스타일 임베딩만 최적화하는 역최적화 방식을 사용합니다.

결과물은 Voice Builder JSON과 같은 형식의 파일이며,
[integration.md](integration.md)의 방법으로 바로 사용할 수 있습니다.

## 1. 녹음 준비

- 조용한 방에서 한 사람만 말하는 깨끗한 WAV를 준비합니다.
- 배경음악, 다른 사람 목소리, 긴 무음은 피하세요. 환경 소리까지 학습될 수 있습니다.
- 평소 말투로 또렷하게 읽은 문장이 좋습니다.
- 과장된 연기 톤은 결과 목소리에도 반영됩니다.
- 파일 대부분이 무음이면 목소리가 아니라 방의 특성을 설명하게 됩니다.

## 2. 오픈소스 도구로 학습하기

### supertonic_embeddings_trainer

Gradio UI가 있어 가장 접근하기 쉽습니다.
요구사항은 Python 3.10+, NVIDIA CUDA GPU, 약 8GB VRAM입니다.
프로젝트가 제시하는 v3 학습 시간은 약 5~6분입니다.

```bash
git clone https://github.com/Saganaki22/supertonic_embeddings_trainer.git
cd supertonic_embeddings_trainer
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu128
pip install -r requirements.txt
python app.py
```

사용 순서:

1. **Setup** 탭에서 Supertonic 3 모델을 다운로드합니다.
2. **Clone Voice** 탭에서 WAV를 업로드합니다.
3. 버전은 반드시 **v3**를 선택합니다. v2와 v3 JSON은 호환되지 않습니다.
4. loss mode는 기본 권장값인 WavLM부터 시도합니다.
5. 학습 후 중간 체크포인트들을 들어보고, 가장 닮으면서 발음이 안정적인 JSON을 고릅니다.

마지막 체크포인트가 항상 가장 좋은 것은 아닙니다.
닮은 정도와 발음 안정성이 함께 좋은 지점을 선택하세요.

### supertonic.embed

연구용 구현입니다. WAV에서 스타일 JSON을 추출하며,
음색(`style_ttl`)과 말 속도(`style_dp`)를 따로 복원합니다.

- 기본 설정: NVIDIA CUDA GPU, 약 10GB VRAM
- `timbre.batch: 1` 설정 시 약 2.5GB VRAM에서도 실행 가능

```bash
git clone https://github.com/kdrkdrkdr/supertonic.embed.git
cd supertonic.embed
pip install -r requirements.txt
# models/README.md 안내에 따라 모델 다운로드
python src/run_extract_style_batch.py my_list.txt --out styles
```

`my_list.txt`에는 녹음 파일 경로를 한 줄에 하나씩 적습니다.

```text
my_voice.wav
recordings/take_03.wav|alice
```

## 3. GPU가 없을 때

### Google Colab으로 학습하기

무료 Colab의 T4 GPU(16GB)로 위 복제 도구를 그대로 돌릴 수 있습니다.
준비된 노트북과 주의사항은 [colab.md](colab.md)를 보세요.

### SuperClonica에 제작 맡기기

비공식 서비스입니다. 5~10초의 깨끗한 녹음과 정확한 대본을 등록하고
제작자에게 주문하면, 결과 데모를 승인한 뒤 JSON을 받는 구조입니다.
본인 NVIDIA GPU가 있으면 worker를 연결해 무료로 학습하는 방법도 제공합니다.

단, 녹음이 외부 서비스나 제작자에게 전달됩니다.
개인정보가 중요하면 로컬 오픈소스 방식을 우선하세요.

### 대량 녹음 피팅

정확한 대본이 붙은 30~50분 분량의 녹음이 있고 품질을 더 끌어올리고 싶다면
`SudoKrondor/supertonic-voices` 같은 피팅 프로젝트도 있습니다.
대신 Linux, NVIDIA GPU, 큰 VRAM과 긴 학습 시간이 필요합니다.
개인용 한 목소리에는 과한 편이고, 제품용 보이스 캐스트 제작에 더 적합합니다.

## 4. 결과 JSON 사용하기

학습 결과 JSON을 이 저장소의 `voices/`에 복사한 뒤 검증하고 합성합니다.
`voices/*.json`은 `.gitignore`로 제외되므로 개인 목소리가 실수로 커밋되지 않습니다.

```bash
python synthesize.py --voice-json voices/my_voice.json --validate-only

python synthesize.py --voice-json voices/my_voice.json \
  --text "안녕하세요. 제 목소리로 만든 음성입니다." \
  --lang ko -o output.wav
```

## 품질 점검

- 참조 녹음과 다른 문장으로도 테스트하세요.
- 한국어뿐 아니라 사용할 언어로 각각 들어보세요.
- 숫자, 날짜, 고유명사가 포함된 문장을 확인하세요.
- 긴 문장에서 단어 반복이나 누락이 없는지 확인하세요.
- 체크포인트별로 닮은 정도와 발음 안정성을 비교하세요.
