# OS Lab Studio

운영체제 개념을 직접 확인하기 위한 데스크톱 실습 프로그램입니다.
운영체제의 자원 관리와 동작 원리를 시각적으로 확인하고,
직접 구현하면서 운영체제의 핵심 개념을 학습하는 것을 목표로 합니다.

## 프로젝트 목표

- 운영체제 핵심 개념 학습
- 실제 시스템 자원 모니터링
- 운영체제 알고리즘 구현 및 시각화
- 계층별 책임 분리 및 소프트웨어 아키텍처 학습
- 테스트 기반의 안정적인 프로그램 개발

## 실행

```powershell
uv sync
uv run python -m os_lab_studio
```

## 테스트

```powershell
uv run python -m pytest -v
```

## 코드가 나뉘는 위치

- `src/os_lab_studio/main.py`는 프로그램 시작점입니다.
- `src/os_lab_studio/app.py`는 화면과 서비스를 연결하는 유일한 조립 위치입니다.
- `src/os_lab_studio/presentation/`은 화면입니다. 측정과 알고리즘은 여기에 두지 않습니다.

---

## 개발 진행 상황

| 단계 | 개발 내용 | 상태 |
|---|---|---|
| DAY 01 | 프로젝트 기본 구조 설계 | 완료 |
| DAY 02 | 시스템 모니터링 서비스 구현 | 완료 |
| DAY 03 | 실시간 시스템 모니터링 GUI | 예정 |

---

## Development Log

### DAY 01 - 프로젝트 초기 환경 및 구조 설계

#### 개발 목표

프로젝트의 기본 실행 환경을 구축하고,
향후 기능 확장을 위한 프로그램 구조를 설계한다.

#### 구현 내용

- OS Lab Studio 프로젝트 생성
- uv 기반 Python 개발 환경 구성
- 프로젝트 기본 디렉터리 구조 설계
- 프로그램 진입점 구현
- AppContext 기본 구조 설계
- Presentation 계층 분리
- 기본 GUI 실행 환경 구축
- pytest 테스트 환경 구성

#### 학습 내용

- Python 프로젝트 구조
- 가상환경과 의존성 관리
- uv를 활용한 프로젝트 관리
- 프로그램 진입점의 역할
- 관심사 분리(Separation of Concerns)
- Git과 GitHub를 활용한 버전 관리

#### 개발 결과

- 프로젝트 기본 골격 구축
- 프로그램 실행 환경 구성

---

### DAY 02 - 시스템 모니터링 서비스 구현

#### 개발 목표

실제 운영체제의 CPU 및 메모리 정보를 수집하고,
GUI와 독립적으로 동작하는 모니터링 서비스를 구현한다.

#### 구현 내용

- 시스템 모니터링 데이터 모델 설계
- SystemProbe 인터페이스 설계
- PsutilSystemProbe 구현
- MonitoringService 구현
- AppContext에 MonitoringService 연결
- 의존성 주입(Dependency Injection) 적용
- FakeSystemProbe 구현
- 시스템 모니터링 단위 테스트 작성

#### 수집 가능한 시스템 정보

- CPU 사용률
- 전체 메모리 용량
- 사용 가능 메모리 용량
- 메모리 사용률

#### 학습 내용

- CPU 및 RAM의 기본 동작 원리
- psutil을 활용한 시스템 정보 수집
- dataclass를 활용한 데이터 모델 설계
- Domain, Ports, Infrastructure의 역할
- 인터페이스와 구현체 분리
- 의존성 주입(DI)
- Fake 객체를 활용한 단위 테스트
- Byte와 GiB 단위 변환

#### 테스트 결과

- 전체 테스트: 7개
- 성공: 7개
- 실패: 0개

#### 개발 결과

- 시스템 모니터링 서비스 구현 완료
- CPU 및 메모리 정보 수집 가능
- 전체 테스트 정상 통과

---
