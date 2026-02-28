# week4'teymişiz 5'te değil :)
# 28.02.2026
# ÖDEV : THY yerine Qatar yazdıracağız metinde.
url = "https://www.milligazete.com.tr/arsiv/2021-01-"
arr = []

for i in range(1, 32):
    # print(url+i) ##çalışmaz çünkü url string i integer
    # print(url+str(i)) ##çalışır ama 01 eklemez 1 ekler, onlar çalışmaz o yüzden aşağıdaki gibi yapıcaz
    if i<10:
        print(url+"0"+str(i))
    else:
        print(url+str(i))

from week5_2 import *
for i in A:
    # print(i)
    # print(i.split(":")) #this is one way, the one i said de ben tam olarak bu şekilde dememiştim
    k1 = i.split(" ") #k1 şu anda bir list. cümledeki kelimeleri içeren bir list

    #aşağıdaki kodlar ödev için denediğim bir şeyler. tamamlayamadım ama henüz
    #bi şey diycem galiba böyle olmuyor he, boşa uğraşıyor olabilirim olmayadabilirim ama replace de var zaten
    index_count = 0
    hold_index = 0
    sent = []

    for word in k1:

        for letter in word:
            if letter == "T":
                hold_index = index_count
                if word[hold_index + 1] == "H":
                    if word[hold_index + 2] == "Y":
                        pass
            index_count += 1

        sent += word + " "
        print(index_count, hold_index, sent)
        index_count = 0


    #bunları denedik öylesine
    # print(k1)
    # print(len(k1))
    # print(k1[0]) ##bununla sadece saati alırız
    # print(k1[1:]) ##bununla da saat dışındaki tüm kelimeleri alırız

    sentence = ""
    for word in k1:
        # aşağıdaki kodu ben yazdım saati yok etmek için
        # for char in word:
        #     if char == ":":
        #         word = ""

        sentence += word + " "
    print(sentence)

    for word in range(len(k1)):
        if word==0:
            pass
        else:
            pass

