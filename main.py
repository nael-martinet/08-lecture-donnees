"""programme principale"""

#### Imports et définition des variables globales

import csv
FILENAME = "listes.csv"

#### Fonctions secondaires

def read_data(filename: str) -> list:
    """retourne le contenu du fichier <filename>

    Args:
        filename (str): nom du fichier à lire

    Returns:
        list: le contenu du fichier (1 list par ligne)
    """
    l = []
    with open(filename, 'r', encoding="utf-8") as f:
        r = csv.reader(f, delimiter=";")
        for v in r:
            l.append([int(x) for x in v])
    return l

def get_list_k(data : list, k: int) -> int:
    """
    renvoie la liste d'une ligne du csv
    
    :param data: le ficheir csv
    :type data: list
    :param k: l'indice de la ligne que l'on veut retourner
    :type k: int
    :return: la ligne k en liste
    :rtype: list
    """
    l = data
    return l[k]

def get_first(l: list) -> int:
    """
    retourne le premeir element de la liste l
    
    :param l: la liste a tester
    :type l: list
    :return: le premier element 
    :rtype: int
    """
    return l[0]

def get_last(l: list) -> int:
    """
    retourne le dernier element de la liste l
    
    :param l: la liste a tester
    :type l: list
    :return: le dernier element 
    :rtype: int
    """
    return l[-1]

def get_max(l: list) -> int:
    """
    retourne le maximum de la liste l
    
    :param l: la liste a itérer
    :type l: list
    :return: le maximum de la liste
    :rtype: int
    """
    a = max(l)
    return a

def get_min(l: list) -> int:
    """
    retourne le minimum de la liste l
    
    :param l: la liste a itérer
    :type l: list
    :return: le minimum de la liste
    :rtype: int
    """
    a = min(l)
    return a

def get_sum(l: list) -> int:
    """
    renvoie la somme de la liste l
    
    :param l: la liste a ester
    :type l: list
    :return: la somme de cette ligne
    :rtype: int
    """
    a = 0
    for i in l:
        a += i
    return a


#### Fonction principale


def main():
    """la fonction pricipale"""
    data = read_data(FILENAME)
    for i, l in enumerate(data):
        print(i, l)
    k = 37
    print(k, get_list_k(data, k))
    print(k, get_max(get_list_k(data, k)))


if __name__ == "__main__":
    main()
