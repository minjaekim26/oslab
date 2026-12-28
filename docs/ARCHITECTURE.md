# 프로젝트 아키텍처

## 설계 방향
MVVM + Clean Architecture

## 현재 구현 구조

    main.py
      |
      v
    app.py
      |-- context.py
      |-- presentation/main_window.py

### main.py
프로그램 진입점.
app.py의 run()을 호출하고 종료 코드를 전달한다.

### app.py
Composition Root.
QApplication 생성, 기본 글꼴 설정,
AppContext 생성 및 MainWindow 실행을 담당한다.

### context.py
AppContext 데이터 클래스.
frozen=True로 필드 재할당을 제한한다.
현재 app_name을 보관한다.

### MainWindow
사용자 화면을 표시한다.
시스템 측정 및 알고리즘을 직접 구현하지 않는다.

## 향후 확장 구조

    os_lab_studio/
        presentation/
        viewmodel/
        application/
        domain/
        ports/
        infrastructure/
        app.py
        context.py

## 계층별 책임
- Presentation: PySide6 화면
- ViewModel: 화면 상태 및 Signal
- Application: 기능 실행 및 Use Case
- Domain: 데이터 모델과 순수 알고리즘
- Ports: Protocol 기반 인터페이스
- Infrastructure: psutil, SQLite, Java 연동
- app.py: 객체 조립 및 의존성 주입

## 설계 규칙
- Domain은 GUI나 외부 라이브러리에 의존하지 않는다.
- 화면에서 시스템 측정을 직접 수행하지 않는다.
- 긴 작업으로 GUI 스레드를 차단하지 않는다.
- 인터페이스와 구체적인 구현체를 분리한다.
- 테스트 가능한 구조를 유지한다.
- 필요한 시점에만 새로운 계층과 파일을 추가한다.

향후 확장 구조는 설계 계획이며 아직 구현된 것은 아니다.
