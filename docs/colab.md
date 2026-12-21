# Google Colab으로 목소리 복제하기

로컬에 NVIDIA GPU가 없어도 Google Colab의 GPU로 목소리 복제 학습을 돌릴 수 있습니다.
2026년 12월 21일 기준으로 확인한 내용입니다.

## 가능한가요?

네. 무료 Colab에서 보통 할당되는 T4 GPU는 VRAM 16GB로,
복제 도구 `supertonic_embeddings_trainer`의 요구사항(약 8GB VRAM)을 충분히 넘습니다.

| 항목 | Colab 무료 | 복제 도구 요구사항 |
|---|---|---|
| GPU | T4 16GB (가용성에 따라 다름) | CUDA GPU, 약 8GB VRAM |
| 세션 | 최대 약 12시간, 유휴 시 더 빨리 종료 | v3 학습 약 5~6분 (프로젝트 제시값) |
| 비용 | 무료 (사용량 제한 있음) | 오픈소스 |

T4는 프로젝트가 측정한 GPU보다 느릴 수 있어 학습이 더 걸릴 수 있지만,
세션 제한 안에 충분히 들어갑니다. GPU가 할당되지 않으면
런타임 유형에서 T4 GPU를 선택했는지, 사용량 제한에 걸리지 않았는지 확인하세요.

## 준비된 노트북

이 저장소의 `notebooks/supertonic_clone_colab.ipynb`를 Colab에서 여세요.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/han0tae/supertonic-voice-guide/blob/main/notebooks/supertonic_clone_colab.ipynb)

노트북 순서:

1. GPU 확인 (`nvidia-smi`, PyTorch CUDA 확인)
2. 복제 도구 클론과 패키지 설치
3. Gradio UI 실행 — Colab에서는 공유 링크가 생성됩니다
4. Setup 탭에서 Supertonic 3 모델 다운로드
5. Clone Voice 탭에서 WAV 업로드, **v3** 선택, 학습
6. 결과 JSON을 찾아 다운로드
7. 다운로드한 JSON으로 한국어 합성 테스트

## 예상 소요 시간 (참고)

아래는 실제 Colab 측정값이 아니라, 프로젝트가 제시한 학습 시간(v3 약 5~6분)에
T4가 더 느린 점을 감안한 추정입니다.

| 단계 | 예상 시간 |
|---|---|
| 런타임 시작 + 패키지 설치 (첫 실행만) | 3~7분 |
| Supertonic 3 모델 다운로드 (첫 실행만) | 1~3분 |
| 목소리 학습 | 8~18분 |

- 처음 한 번: 총 **15~30분**
- 같은 세션에서 두 번째 목소리: 설치·다운로드가 끝나 있어 **10~20분**
- 기본 설정은 최대 3000스텝이지만 보통 500스텝쯤에서 조기 종료됩니다.
- 조기 종료가 걸리지 않으면 더 길어질 수 있습니다. 250스텝마다 체크포인트 JSON이
  저장되니, 중간 결과를 들어보고 쓸 만하면 거기서 멈춰도 됩니다.

## 주의사항

- **녹음이 Google 서버로 올라갑니다.** 로컬 학습과 달리 참조 음성이 Colab 런타임에 저장됩니다.
  세션이 끝나면 런타임 파일은 사라지지만, 민감한 녹음이면 로컬 방식을 우선하세요.
- **Gradio 공유 링크는 공개 URL입니다.** 링크를 아는 사람은 UI에 접근할 수 있습니다.
  노트북은 `auth`로 비밀번호를 걸도록 돼 있으니, 실행 전에 비밀번호를 바꾸고 링크를 공유하지 마세요.
- **결과 JSON을 세션 종료 전에 다운로드하세요.** 런타임이 종료되면 학습 결과와 체크포인트가 사라집니다.
  오래 보관하려면 Google Drive에 복사하는 셀을 추가하세요.
- 무료 GPU는 보장되지 않습니다. 할당 실패나 사용량 제한이 뜨면 시간을 두고 다시 시도하세요.
- 본인 목소리이거나 명시적 동의를 받은 목소리만 복제하세요.

## 다른 작업도 Colab에서 되나요?

- **합성**: 됩니다. CPU 런타임에서도 `pip install supertonic` 후 JSON으로 합성할 수 있습니다.
- **새 목소리 만들기(VoiceLab)**: 됩니다. CPU 작업이라 GPU 런타임이 필요 없습니다.
- **대량 녹음 피팅**: 24GB급 GPU가 필요해 무료 T4로는 어렵습니다.
