with open("input.txt", "r", encoding="utf-8") as f:
    s = f.readlines()
    naujas = []
    tekstas = [x for x in s]
    for i in tekstas:
        i = i.strip()
        if i:
            naujas.append(i)
    grp_1 = naujas[0]
    grp_2 = naujas[0]
    for j in naujas:
        if j > grp_1:
            grp_1 = j
        if j < grp_1:
            grp_2 = j
    list = []
    list.append(grp_1)
    list.append(grp_2)
    gr_sk = len(list)
    gr_sk_str = str(gr_sk)
with open("output.txt", "w", encoding="utf-8") as file:
    file.write(gr_sk_str+"\n")
    file.write(grp_2+"\n")
    file.write(grp_1+"\n")

    # gr_sk = 0
    # for el in list3:
    #     gr_sk += 1
    # print(gr_sk)
    # print(type(grp_2))
    # print(grp_1)