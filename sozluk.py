sozluk = {
            "CRINGE": "Garip ya da utandırıcı bir şey",
            "LOL": "Komik bir şeye verilen cevap",
            "SHEESH": "onaylamamak",
             "ROFL":"bir şakaya karşılık cevap"
    
            }

word = input("Anlamadığınız bir kelime yazın (hepsini büyük harflerle yazın!): ")

if word in sozluk.keys():
    print(sozluk[word])
else:
   print("Maalesef böyle bir kelime sözlükte yok")
