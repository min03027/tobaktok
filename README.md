# ASR v5 Local Starter (macOS/Windows)

이 저장소는 **메인 코드(= 너의 `final_stable_diarization_v5_reborn_for_py312.py`)를 수정하지 않고**
로컬 VSCode에서 실행할 수 있도록 필요한 파일만 모아둔 스타터 킷입니다.

> **중요:** 메인 파이썬 파일은 여기 포함되어 있지 않습니다.  
> 실행할 때 **Jupyter 노트북을 열고, 메인 코드를 한 셀에 그대로 붙여넣어** 실행하세요.

---

## 0) 선행 설치 (macOS)
- Homebrew가 없다면 먼저 설치
- FFmpeg 설치:
```bash
brew install ffmpeg
```
- (드물게 필요) `soundfile` 에러가 나면:
```bash
brew install libsndfile
```

## 1) 가상환경 & 의존성
```bash
python3.12 -m venv .venv
source .venv/bin/activate   # Windows는 .\.venv\Scripts\activate
python -m pip install -U pip wheel setuptools
pip install -r requirements.txt
```

## 2) 저장 경로(코드 수정 없이 쓰려면)
메인 코드는 `/content/outputs` 에 저장합니다. 로컬에서도 그대로 쓰려면 한 번만 준비:
```bash
sudo mkdir -p /content/outputs
sudo chown "$USER" /content /content/outputs
```

## 3) VSCode에서 실행 (Jupyter 권장)
1. 이 폴더를 VSCode로 열기
2. Python 인터프리터를 `.venv`로 선택
3. **Jupyter 새 노트북 생성** → `notebooks/start_here.ipynb`를 열어도 됩니다.
4. 노트북의 두 번째 셀(비어 있음)에, **메인 코드 전체**(`final_stable_diarization_v5_reborn_for_py312.py`)를 **그대로 붙여넣기**
5. 셀 실행 → `files.upload()`에서 파일 선택 창이 뜨거나 콘솔에 경로 입력 프롬프트가 나옵니다.

### 참고
- `colab_shim.py` + `sitecustomize.py` 덕분에 **메인 코드를 수정하지 않아도**
  `from google.colab import files` 가 로컬에서도 동작합니다.
- 실시간 테이블(HTML 갱신)은 **노트북 모드**에서 가장 잘 보입니다.
- 터미널에서 `python 메인.py`로 실행하면 표 갱신은 보이지 않고 로그/저장만 됩니다.

---

## 4) GitHub 업로드
```bash
git init
git add .
git commit -m "add ASR v5 local starter"
git branch -M main
git remote add origin https://github.com/<you>/<repo>.git
git push -u origin main
```

---

_생성: 2025-09-30T09:52:40_
