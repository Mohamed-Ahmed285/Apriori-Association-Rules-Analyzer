import pandas as pd
from itertools import combinations
import json

def run_apriori(min_support: float, min_confidence: float):
    support_dic = {}

    def get_freq(C, transactions, min_support):
        min_support_count = min_support * len(transactions)
        L = []
        for itemset in C:
            count = 0
            for transaction in transactions:
                if set(itemset).issubset(transaction):
                    count += 1
            if count >= min_support_count:
                L.append(itemset)
                support_dic[tuple(sorted(itemset))] = count
        return L

    def join(L, k):
        C = []
        size = len(L)
        # if (k == 1):
        #     for i in range(size):
        #         for j in range(i + 1, size):
        #             t = sorted(list(set(L[i] + L[j])))
        #             if t not in C:
        #                 C.append(t)
        # else:
        for i in range(size):
            for j in range(i + 1, size):
                if L[i][:-1] == L[j][:-1]:
                    t = sorted(list(set(L[i] + L[j])))
                    if t not in C:
                        C.append(t)
        return C

    def generate_all_association_rules(L, support_dic, transactions):
        rules = []
        total_trans = len(transactions)
        for k, itemsets in L.items():
            if k < 2:
                continue
            for itemset in itemsets:
                n = len(itemset)
                for i in range(1, n):
                    for X in combinations(itemset, i):
                        Y = tuple(sorted(set(itemset) - set(X)))
                        X = tuple(sorted(X))
                        supp_X = support_dic[X] / total_trans
                        supp_Y = support_dic[tuple(sorted(Y))] / total_trans
                        supp_XY = support_dic[tuple(sorted(itemset))] / total_trans
                        conf = supp_XY / supp_X
                        lift = supp_XY / (supp_X * supp_Y)
                        rules.append((list(X), list(Y), supp_XY, conf, lift))
        return rules

    data = pd.read_excel('Horizontal_Format.xlsx')
    transactions = []
    for row in data['items']:
        items = [x.strip().upper() for x in row.split(',')]
        transactions.append(sorted(set(items)))

    itemset_size = 1
    C = {}
    L = {}

    C[itemset_size] = []
    for transaction in transactions:
        for item in transaction:
            t = [item]
            if t not in C[itemset_size]:
                C[itemset_size].append(t)   

    while True:
        L[itemset_size] = get_freq(C[itemset_size], transactions, min_support)
        C[itemset_size + 1] = join(L[itemset_size], itemset_size + 1)
        if len(C[itemset_size + 1]) == 0:
            break
        itemset_size += 1

    for k in L.keys():
        print(f"\nFrequent itemsets of size {k}:")
        for itemset in L[k]:
            print(itemset, "=> support:", support_dic.get(tuple(itemset), 0))

    print("-------------------------------------------------------------------")
    
    rules = generate_all_association_rules(L, support_dic, transactions)

    print("\nAll Association Rules:")
    for X, Y, supp, conf , lift in rules:
        if (conf > min_confidence):
            print(f"{X} => {Y}  (support: {supp:.2f}, confidence: {conf:.2f} , lift: {lift:.2f}). <STRONG RULE>")
        else:
            print(f"{X} => {Y}  (support: {supp:.2f}, confidence: {conf:.2f} , lift: {lift:.2f}). <NOT STRONG RULE>")

   
    # ==================== JSON output ====================
    frequent_itemsets_json = []
    for k, itemsets in L.items():
        for itemset in itemsets:
            frequent_itemsets_json.append({
                "size": k,
                "items": itemset,
                "support_count": support_dic.get(tuple(itemset), 0)
            })

    rules_json = []
    for X, Y, supp, conf, lift in rules:
        rules_json.append({
            "X": X,
            "Y": Y,
            "support": supp,
            "confidence": conf,
            "lift": lift,
            "strong": conf > min_confidence
        })

    output = {
        "frequent_itemsets": frequent_itemsets_json,
        "association_rules": rules_json
    }

    return output


if __name__ == "__main__":
    result = run_apriori(0.6, 0.8)