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

## 다음 작업: DAY 02

상태: 시작 전

### 학습 목표
- Domain과 Infrastructure 계층 이해
- Protocol 인터페이스 이해
- 의존성 주입 이해
- SystemProbe 설계
- Fake Object를 활용한 테스트

### 작업 순서
1. 기존 폴더 및 파일 구조 확인
2. Domain 데이터 모델 설계
3. SystemProbe Protocol 정의
4. psutil 기반 구현체 설계
5. 의존성 주입 연결
6. pytest 테스트
7. 학습 기록 업데이트
8. Git Commit 및 Push
