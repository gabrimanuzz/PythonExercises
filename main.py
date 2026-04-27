def Ex1():
    arr = []
    for i in range(0, 5):
        newValue = int(input(f"inserire numero ({i}): "))
        arr.append(newValue)

    print(arr)

    newArr = []
    for i in range(4, -1, -1):
        newArr.append(arr[i])

    print(newArr)

def BubbleSort(arr):
    for i in range(0, len(arr)):
        for j in range(0, len(arr) - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]





def CalculatePoker(mano):
    ORDINE = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]

    conteggio = {}
    for carta in mano:
        valore = carta[0]
        if valore not in conteggio:
            conteggio[valore] = 0
        conteggio[valore] = conteggio[valore] + 1

    tris = 0
    poker = 0
    for valore in conteggio:
        if conteggio[valore] == 3:
            tris = tris + 1
        if conteggio[valore] == 4:
            poker = poker + 1

    scale = 0
    semi = ["cuori", "quadri", "picche", "fiori"]
    for seme in semi:
        indici = []
        for carta in mano:
            if carta[1] == seme:
                indici.append(ORDINE.index(carta[0]))
        indici.sort()

        lunghezza = 1
        for i in range(1, len(indici)):
            if indici[i] == indici[i - 1] + 1:
                lunghezza = lunghezza + 1
                if lunghezza == 3:
                    scale = scale + 1
            else:
                lunghezza = 1

    print("Tris:", tris)
    print("Poker:", poker)
    print("Scale:", scale)


mano = [
    ("3", "cuori"), ("3", "picche"), ("3", "fiori"),   # tris di 3
    ("7", "quadri"), ("8", "quadri"), ("9", "quadri"), ("10", "quadri"),  # scala+poker di quadri
    ("K", "picche"), ("Q", "cuori"), ("J", "fiori"),
    ("A", "cuori"), ("2", "picche"), ("5", "fiori")
]



if __name__ == '__main__':
    CalculatePoker(mano)
