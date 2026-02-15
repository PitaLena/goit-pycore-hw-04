import sys
from pathlib import Path
from colorama import init, Fore, Style


def main():
    init(autoreset=True)

    if len(sys.argv) != 2:
        print("Використання: python3 task_3.py <шлях до дирукторії>")
        return

    path = Path(sys.argv[1])

    if not path.exists():
        print(Fore.RED + "Шлях не існує!")
        return

    if not path.is_dir():
        print(Fore.RED + "Це не директорія!")
        return

    print(Fore.BLUE + path.name + Style.RESET_ALL)

    for item in sorted(path.iterdir()):
        if item.is_dir():
           
            print("    " + Fore.BLUE + item.name + Style.RESET_ALL)

            for subitem in sorted(item.iterdir()):
                if subitem.is_file():
                    print("        " + Fore.YELLOW + subitem.name + Style.RESET_ALL)

        else:
            print("    " + Fore.YELLOW + item.name + Style.RESET_ALL)


if __name__ == "__main__":
    main()


    # python task_3.py /Users/olenapita/pprojects/goit-pycore-hw-04/task_1
    # python task_3.py /Users/olenapita/pprojects/goit-pycore-hw-04/task_2
    # python task_3.py /Users/olenapita/pprojects/goit-pycore-hw-04/task_7