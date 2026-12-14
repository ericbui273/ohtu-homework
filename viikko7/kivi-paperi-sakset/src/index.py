from pelitehdas import PeliTehdas

def main():
    while True:
        print("Valitse pelataanko"
              "\n (a) Ihmistä vastaan"
              "\n (b) Tekoälyä vastaan"
              "\n (c) Parannettua tekoälyä vastaan"
              "\nMuilla valinnoilla lopetetaan"
              )

        vastaus = input()

        if vastaus.endswith(("a", "b", "c")):
            peli = PeliTehdas().luo_peli(vastaus[-1])
            peli.pelaa()
        else:
            break


if __name__ == "__main__":
    main()
