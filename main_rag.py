from src.menu.menu_rag import MenuRag

def main():
    menu = MenuRag()

    while True:
        menu.display_menu()
        choice = input("Seleccione una opción: ")
        if choice == '7':
            print("Saliendo del programa...")
            break
        menu.handle_choice(choice)


if __name__ == "__main__":
    main()