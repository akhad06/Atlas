from dispatcher import Dispatcher


def main():
    dispatcher = Dispatcher()

    print("================================")
    print("        ATLAS ASSISTANT")
    print("================================")
    print("Напиши команду или 'exit' для выхода.")
    print()

    while True:
        command = input("atlas> ")

        if command.lower().strip() == "exit":
            print("Atlas завершает работу.")
            break

        if not command.strip():
            continue

        print("✓ Выполняю...")

        result = dispatcher.dispatch(command)

        print(f"✓ {result}")
        print()


if __name__ == "__main__":
    main()
