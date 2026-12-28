# OS Lab Studio

운영체제 개념을 직접 확인하기 위한 데스크톱 실습 프로그램입니다. 현재는 0단계 골격만 있습니다.

## 실행

```powershell
uv sync
uv run python -m os_lab_studio
```

## 테스트

```powershell
uv run pytest
```

## 코드가 나뉘는 위치

- `src/os_lab_studio/main.py`는 프로그램 시작점입니다.
- `src/os_lab_studio/app.py`는 화면과 이후 서비스를 연결하는 유일한 조립 위치입니다.
- `src/os_lab_studio/presentation/`은 화면입니다. 측정과 알고리즘은 여기에 두지 않습니다.
