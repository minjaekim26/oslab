# 개발 진행 상황

## DAY 01 - 2026-12-28

상태: 완료

### 완료 작업
- Python 3.12.10 설치
- Git 설치
- Python 가상환경 생성
- PySide6, psutil, PyQtGraph, pytest 설치
- main.py 프로그램 진입점 확인
- app.py 객체 조립 및 실행 구현 확인
- context.py AppContext 확인
- main_window.py 기본 GUI 확인
- GUI 실행 성공
- psutil 시스템 정보 측정 성공
- pytest 자동 테스트 성공
- Git Commit 성공
- GitHub oslab 저장소 업로드 성공

### 기존 코드 구조
- main.py: 프로그램 진입점
- app.py: 객체 조립 및 GUI 실행
- context.py: AppContext 데이터 클래스
- presentation/main_window.py: 메인 화면

### 확인된 함수
app.py:
- build_context()
- create_application()
- create_main_window()
- run()

AppContext:
- dataclass(frozen=True)
- app_name: str

### 시스템 측정 결과
- CPU 사용률: 6.5%
- RAM 사용률: 76.7%
- 전체 RAM: 약 15.73 GiB
- 사용 가능 RAM: 약 3.67 GiB

위 수치는 DAY 01 테스트 당시 측정값이다.

### 확인된 Git Commit
5879b6b Day 01: Initialize OS Lab Studio

## DAY 02 - 2026-12-29

상태: 구현 및 테스트 완료 (Git 업로드 대기)

### 학습 목표
- Domain과 Infrastructure 계층 이해
- Protocol 인터페이스 이해
- 의존성 주입 이해
- SystemProbe 설계
- Fake Object를 활용한 테스트

### 완료 작업
- 기존 폴더 및 파일 구조 확인
- Domain 데이터 모델 설계
- dataclass를 활용한 데이터 모델 구현
- SystemProbe Protocol 정의
- psutil 기반 PsutilSystemProbe 구현
- MonitoringService 구현
- AppContext에 MonitoringService 추가
- app.py에서 의존성 주입 연결
- FakeSystemProbe 구현
- 시스템 모니터링 단위 테스트 작성
- CPU 및 메모리 정보 측정 확인
- pytest 전체 테스트 성공
- README.md 개발 기록 업데이트

### 핵심 학습 개념

#### Domain
- 프로그램의 핵심 데이터와 개념을 정의하는 계층
- 외부 라이브러리에 대한 의존성을 최소화

#### Protocol
- 객체가 제공해야 하는 기능을 정의하는 인터페이스
- 구현체를 직접 참조하지 않고 기능을 사용할 수 있음

#### Infrastructure
- 실제 운영체제 및 외부 라이브러리와 연결하는 계층
- psutil을 이용하여 시스템 정보를 수집

#### Dependency Injection (DI)
- 필요한 객체를 외부에서 전달하는 설계 방식
- 객체 간 결합도를 낮춤
- 실제 구현체와 테스트 구현체를 교체할 수 있음

#### Fake Object
- 실제 시스템 환경에 의존하지 않는 테스트용 객체
- 일정한 데이터를 제공하여 테스트 결과의 일관성을 확보

### 수집 가능한 시스템 정보
- CPU 사용률 (%)
- 전체 RAM 용량 (GiB)
- 사용 가능 RAM 용량 (GiB)
- RAM 사용률 (%)

### 오류 및 해결 과정

#### 오류 01 - memory 변수 미정의
- 오류 유형: NameError
- 원인: memory 변수가 정의되지 않은 상태에서 접근
- 해결: 메모리 데이터를 먼저 수집한 후 변수에 접근

#### 오류 02 - context 변수 미정의
- 오류 유형: NameError
- 원인: context 객체가 생성되지 않은 상태에서 접근
- 해결: build_context()를 통해 객체를 생성한 후 접근

#### 오류 03 - AppContext 생성자 인자 불일치
- 오류 유형: TypeError
- 오류 메시지:
  AppContext.__init__() got an unexpected keyword argument 'monitoring_service'
- 원인: AppContext 정의와 build_context()의 전달 인자가 일치하지 않음
- 해결: AppContext에 필요한 필드를 정의하고 객체 조립 구조를 일치시킴
#### 오류 04 - 테스트 모듈 검색 경로 문제
- 오류 유형: ModuleNotFoundError
- 오류 메시지: No module named 'tests'
- 발생 명령어: uv run pytest -v
- 원인: pytest 실행 방식에 따른 Python 모듈 검색 경로 차이
- 해결: uv run python -m pytest -v 명령어 사용
- 해결 결과: 전체 테스트 정상 통과
- 학습 내용: Python 모듈 실행 방식과 모듈 검색 경로의 관계

### 테스트 결과
- 전체 테스트: 7개
- 성공: 7개
- 실패: 0개
- 결과: 7 passed

### 개발 결과
- GUI와 독립적인 시스템 모니터링 기능 구현
- 실제 시스템 정보 수집 가능
- 테스트용 구현체를 통한 독립적인 테스트 가능
- 전체 테스트 정상 통과

### Git Commit
- 업로드 후 기록 예정

---

## 다음 작업: DAY 03

상태: 시작 전

### 학습 목표
- PySide6 위젯 이해
- GUI와 서비스 계층 연결
- Signal과 Slot 이해
- QTimer 동작 원리 이해
- 이벤트 루프 이해
- 실시간 데이터 시각화 이해

### 작업 순서
1. 기존 GUI 코드 구조 확인
2. MonitoringService와 GUI 연결
3. CPU 사용률 표시
4. 전체 RAM 용량 표시
5. 사용 가능 RAM 용량 표시
6. RAM 사용률 표시
7. QProgressBar 적용
8. QTimer를 이용한 주기적 갱신
9. PyQtGraph를 이용한 실시간 그래프 구현
10. GUI 실행 및 테스트
11. README.md 업데이트
12. PROGRESS.md 업데이트
13. Git Commit 및 Push
