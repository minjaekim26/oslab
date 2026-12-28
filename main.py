from os_lab_studio.app import run

print("1. main.py 실행 시작")


def main() -> None:
    print("2. main 함수 실행")
    raise SystemExit(run())


if __name__ == "__main__":
    print("3. 프로그램 실행 준비")
    main()
