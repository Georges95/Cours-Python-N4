def main() -> None:
    while True:
        print()
        print("=== MENU ===")
        print("1 - Dire bonjour")
        print("2 - Addition")
        print("3 - Vérifier majeur")
        print("4 - Quitter")

        choice = input("Choix : ")

        if choice == "1":
            name = input("Prénom : ")
            if name == "":
                print("Tu n'as rien écrit.")
            else:
                print(f"Bonjour {name} 👋")

        elif choice == "2":
            a_text = input("Premier nombre : ")
            b_text = input("Deuxième nombre : ")

            # petite validation simple pour accepter un seul "."
            if a_text.replace(".", "", 1).isdigit() and b_text.replace(".", "", 1).isdigit():
                a = float(a_text)
                b = float(b_text)
                print(f"{a} + {b} = {a + b}")
            else:
                print("Erreur : tu dois entrer des nombres.")

        elif choice == "3":
            age_text = input("Âge : ")
            if age_text.isdigit():
                age = int(age_text)
                if age >= 18:
                    print("Tu es majeur ")
                else:
                    print("Tu es mineur ")
            else:
                print("Erreur : âge invalide.")

        elif choice == "4":
            print("Au revoir ")
            break

        else:
            print("Choix invalide, recommence.")


if __name__ == "__main__":
    main()
