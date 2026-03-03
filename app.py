def main():
    try:
        with open ("input.txt", "r") as file:
            righe= file.readline()

        tot_righe = len(righe)
        tot_parole = sum (len(righe.split()) for i in righe)

        print (f"Numero totale di righe è:{tot_righe}")
        print (f"Numero totale di parole è:{tot_parole}")

    except FileNotFoundError:
        print("Attenzion: il file 'input.txt' non è stato trovato")

if __name__ == "__main__":
    main()