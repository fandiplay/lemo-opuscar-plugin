[🇺🇸 EN](../../README.md) · [🇨🇳 简中](README.zh-CN.md) · [🇯🇵 日本語](README.ja.md) · **🇰🇷 한국어** · [🇫🇷 FR](README.fr.md) · [🇧🇷 PT-BR](README.pt-BR.md) · [🇹🇷 TR](README.tr.md) · [🇮🇩 ID](README.id.md) · [🇪🇸 ES](README.es.md)

# Lemo-Opuscar — Claude로 애니메이션 영상 만들기

그림 스타일을 고르고 아이디어를 말하면, Claude가 영상을 만들어 줍니다.

고를 수 있는 스타일은 **99가지**입니다: 어린이 크레용 그림, 수채화,
유화, 만화, 80년대 애니메이션, TV 뉴스 스타일, 칠판 스타일 등
그 밖에도 많습니다.

모든 스타일의 예시는 여기서 볼 수 있습니다:
**https://fandiplay.github.io/lemo-opuscar-plugin/**

그 미리보기 페이지에서는 상단의 언어 버튼으로 표시 언어를
**Indonesia / English** 로 바꿀 수 있습니다. 거기에는 이 GitHub
저장소로 가는 링크도 있습니다.

> 이 가이드는 **브라우저용 Claude**(claude.ai)를 위한 것입니다.
> 코딩을 몰라도 되고, 휴대폰이나 컴퓨터에 아무것도 설치할 필요가
> 없습니다.

---

## 사용 방법 (5단계)

### 1단계 — Claude에 skill 설치하기 (한 번만)

1. skill 파일을 준비하세요: **`lemo-opuscar.skill`**(이 가이드와 함께
   공유된 파일 / 커뮤니티에서 받은 파일).
2. **claude.ai**를 열고 **Settings → Capabilities**로 가서
   **Code execution and file creation**을 켜세요(새 화면에서는
   **Create and edit files**라고 표시됩니다).
3. **Customize → Skills**를 열고 **+** 버튼을 누른 뒤
   **Create skill**, 그다음 **Upload a skill**을 선택하세요.
4. `lemo-opuscar.skill` 파일을 선택하고, skill이 **켜져(ON)** 있는지
   확인하세요.

끝입니다. 이 skill은 이제 당신의 Claude 계정에 연결됐습니다.

### 2단계 — Claude에게 영상 요청하기

새 채팅을 열고, 이런 메시지를 보내세요(내용만 바꾸면 됩니다):

```text
/lemo-opuscar
Style: crayon-book
Format: 9:16
이야기: 한밤중에 울고 있는 아기
길이: 10초
```

- **Style** = 그림 스타일입니다. 위 미리보기 링크에서 스타일 선택지를
  보고 그 이름을 적으세요. 잘 모르겠다면
  `Style: 어울리는 걸로 골라줘`라고만 적어도 됩니다.
- **Format** = `9:16`은 세로 영상(TikTok/Reels/Shorts),
  `16:9`는 가로 영상(YouTube)입니다.
- **이야기** = 영상 아이디어입니다. 한 문장이면 충분합니다.
- **길이** = 영상이 대략 몇 초인지입니다.

### 3단계 — Claude가 내레이션 문장을 줍니다

Claude는 **내레이션 문장**(영상에서 읽어 줄 말)을 복사하기 쉬운
하나의 블록으로 답하고, 장면에 대한 설명도 함께 줍니다.

이 단계에서 Claude는 일단 멈춥니다. 정상이며 오류가 아닙니다.

### 4단계 — 내레이션 음성(VO) 만들기

1. Claude의 내레이션 문장을 복사하세요.
2. 좋아하는 **텍스트 음성 변환(TTS)** 앱/웹사이트에 붙여넣으세요.
3. 생성한 뒤, 음성을 **WAV 또는 MP3** 파일로 다운로드하세요.

문장을 몰래 바꾸지 마세요. TTS에서 문장을 바꿨다면, 나중에 새 버전의
문장을 Claude에게 보내세요.

### 5단계 — Claude에게 다시 보내고 영상 받기

같은 채팅에서:

1. 내레이션 문장을 다시 붙여넣으세요.
2. 아까 다운로드한 음성(VO) 파일을 첨부하세요.
3. 보내세요.

Claude가 장면을 만들고, 먼저 **미리보기 이미지**를 보여줘서 확인을
받은 뒤, **MP4 영상 파일**로 렌더링합니다. 다운로드해서
TikTok/Reels/YouTube에 올릴 수 있습니다.

작은 참고: 최종 영상 길이는 당신의 VO 길이를 따릅니다(끝에 약 1초가
더해지므로), 처음 요청한 길이와 조금 다를 수 있습니다. 정상입니다.

---

## 다른 예시

```text
/lemo-opuscar
Style: impasto
Format: 16:9
이야기: 비 내리는 작은 마을, 그리고 해가 뜬다
길이: 20초
```

```text
/lemo-opuscar
Style: 어울리는 걸로 골라줘
Format: 9:16
이야기: 하늘은 왜 파란가요? 초등학생에게 설명해 주세요
길이: 30초
```

이미 자기 내레이션 문장과 음성이 있나요? 첫 메시지에서 둘을 함께
보내면 내레이션 단계는 건너뜁니다.

---

## 문제가 생기면

- **skill이 안 보이거나 작동하지 않음** — **Code execution**이 켜져
  있는지(1단계 2번)와 Customize → Skills에서 skill이 **ON**인지
  확인하세요. 그다음 새 채팅을 시작하세요.
- **skill 업로드 실패** — 업로드하는 파일이 다른 파일이 아니라
  `lemo-opuscar.skill`인지 확인하세요. GitHub에서 ZIP으로
  다운로드했다면, 안의 폴더 이름이 `lemo-opuscar`여야 합니다.
- **Claude가 내레이션을 준 뒤 멈춤** — 원래 그런 흐름입니다.
  4단계와 5단계로 계속 진행하세요.
- **결과가 스타일 예시와 달라 보임** — 일부 스타일은 원래 특정
  사진/소재을 사용하므로, 당신의 이야기에 맞춘 결과는 조금 다르게
  보일 수 있습니다. 같은 채팅에서 Claude에게 수정을 요청하세요.
  예를 들어 "색을 더 밝게 해줘"나 "마지막 장면을 웃는 아기로
  바꿔줘"처럼요.
- **Claude가 렌더링할 수 없다고 함** — `scene.html` 파일과 로컬
  렌더링 단계를 달라고 하세요. 빈 영상은 받지 마세요.

---

## 라이선스 (중요, 짧은 버전)

- 이 skill로 **당신이 만든 영상**은 당신의 것이며, 상업적으로 사용할
  수 있습니다.
- 이 skill/패키지 자체는 **재판매할 수 없습니다**. 안에 든 스타일
  가이드는 Lemo-Opuscar by Lemomo (LemoLab)의 CC BY-NC 4.0
  라이선스입니다. 상업 라이선스가 필요하면
  lemomo.studio@gmail.com으로 연락하세요.
- 자세한 내용: 이 저장소의 `LICENSE` 파일과 `LICENSES/` 폴더를
  보세요.

스타일 출처: [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar)
by Lemomo (LemoLab). 플러그인 패키징 + VO 워크플로: Arfan Arfandi.
