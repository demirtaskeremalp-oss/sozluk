meme_dict = {
    "LOL": "Komik bir seye verilen cevap",
    "CRINGE": "Garip ya da utandirici bir sey",
    "ROFL": "Bir sakaya karsilik cevap",
    "SHEESH": "Onaylamamak",
    "CREEPY": "Korkunc",
    "AGGRO": "Agresiflesmek/sinirlenmek",
    "GG": "Iyi oyundu (Good Game)",
    "AFK": "Klavyeden uzak",
    "BRB": "Hemen donuyorum",
    "NGL": "Yalan soylemiyorum",
}

for _ in range(5):
    word = input("Kelime yazin: ").strip().upper()

    if word in meme_dict:
        print("VAR ->", meme_dict[word])
    else:
        print("YOK")
        choice = input("Sozluge eklemek ister misiniz? (e/h): ").strip().lower()
        if choice == "e":
            meaning = input("Anlamini yazin: ").strip()
            if meaning:
                meme_dict[word] = meaning
                print("Eklendi:", word, "->", meme_dict[word])
            else:
                print("Bos anlam eklenmedi.")
