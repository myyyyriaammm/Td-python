import string

def nombremots(texte):
    return len(texte.split(" "))

def occMots(texte):
    dict={}
    for mot in texte.split(" "):
        mot=mot.strip(string.punctuation).lower()
        dict[mot]=dict.get(mot,0)+1
    return dict    

def longueurmoyen(text):
    mot=text.split(" ")
    longueur= [len(m) for m in mot]
    moy = sum(longueur)/len(longueur)
    occ = occMots(text)  
    occMax = max(occ.values())
    l = [k for k,v in occ.items() if v== occMax ] 
    return l,occMax, moy

def  palindromes(text):
    palindromes = [mot for mot in text.split(" ") if mot == mot[::-1]]

def nbrphrases(texte):
    nb = 0
    for c in texte:
        if c == "." or c == "!" or c == "?":
            nb = nb + 1
    return nb

def longphrases(texte):
    phrases = []
    phrase = ""
    for c in texte:
        phrase = phrase + c   
        if c == "." or c == "!" or c == "?":
            phrases.append(phrase.strip())
            phrase = ""

    longueurs = []
    for ph in phrases:   
        longueurs.append(len(ph))
    return longueurs        
     
def typePonctuation(texte):
    ponctuations = []
    for c in texte:
        if c in string.punctuation and c not in ponctuations:
            ponctuations.append(c)
    return ponctuations        

def diversite_vocabulaire(texte):
    mots = texte.split(" ")
    uniques = []
    for mot in mots:
        m = mot.strip(string.punctuation).lower()
        if m != "" and m not in uniques:
            uniques.append(m)
    return len(uniques)



with open('data.txt', 'rt') as file:
    data = file.read()
    nbmots = nombremots(data)
    print(f'nombre de mots est:{nbmots}')
    print("La frequence des mots est:", occMots(data))
    maxMots, maxOcc, moy = longueurmoyen(data)
    print(f"les mots les plus utilises sont {maxMots} utilise {maxOcc} fois")
    print(f"les palindromes : {palindromes(data)}")
    print("nombre de phrases dans le texte:",nbrphrases(data))
    print("Types de ponctuation utilises :", typePonctuation(data))
    occ = occMots(data)
    liste_mots = list(occ.items())
    liste_mots.sort(key=lambda x: x[1], reverse =True)
    print("Top 10 des mots :", liste_mots[:10])
    phrases = longphrases(data)
    phrases_triees = sorted(phrases, key=lambda x: len(x), reverse=True)
    print("Les 5 phrases les plus longues sont :", phrases_triees[:5])
    print("Diversité du vocabulaire :", diversite_vocabulaire(data))
