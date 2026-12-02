def otvet(connected, res2):
    alf = []
    for i in connected:
        if type(i) == str:
            alf.append(i)    
    o = []
    for pair in res2:
        m1 = pair[0]
        m2 = pair[1]
        if alf.index(m1) < alf.index(m2):
            p = [m1, m2]
        else:
            p = [m2, m1]
        if p not in o:
            o.append(p)
    # print(o)
    chain = [o[0][0], o[0][1]]
    for pair in o:
        if pair[0] == chain[-1]:
            chain.append(pair[1]) 
    d = connected[connected.index(chain[1]) + 1] - connected[connected.index(chain[0]) + 1]
    print("Расстояние:", d, "см")
    for letter in chain:
        koord = connected[connected.index(letter) + 1]
        print(letter, koord)


def maximum(connected, k):
    # print(connected)
    maxx = -99999999999999
    used = []
    used2 = []
    count = []
    index = []
    result = []
    res = []
    res2 = []
    for i in range(1, len(connected)+1, 2):
        for j in range(1, len(connected)+1, 2):
            pair = connected[i-1]+connected[j-1]
            if i != j and pair not in used and pair[::-1] not in used:
                r = abs(connected[i] - connected[j])
                used.append(pair)
                used.append(pair[::-1])
                count.append(r)
    count = sorted(count)
    for i in range(len(count)):
        for j in range(len(count)):
            if count[i] == count[j] and i != j:
                q += 1
                if q == k:
                    maxx = max(maxx, count[i], count[j])
            else:
                q = 1
    for i in range(1, len(connected)+1, 2):
        for j in range(1, len(connected)+1, 2):
            if i != j and pair not in used:
                r = abs(connected[i] - connected[j])
                if r == maxx:
                    index.append([i, j])
    for i in index:
        met1, met2 = i[0]-1, i[1]-1
        r = [connected[met1], connected[met2]]
        result.append(r)
    for i in range(0, len(result)):
        i1, i2 = result[i][0], result[i][1]
        res.append([i1, i2])
        used2.append([i1, i2])
    for i in range(len(res)-1):
        if res[i] != res[i+1][::-1]:
            res2.append(res[i][::-1])
    otvet(connected, res2)
       

def sort(metki, koord, k):
    for i in range(len(koord)):
        temp_koord = koord[i:]
        minn = min(temp_koord)
        i_minn = i + temp_koord.index(minn)

        koord[i], koord[i_minn] = koord[i_minn], koord[i]
        metki[i], metki[i_minn] = metki[i_minn], metki[i]
        
    connected = []
    for i in range(len(koord)):
        connected.append(metki[i])
        connected.append(koord[i])
        
    # return connected
    maximum(connected, k)


def main():
    n, k = 7, 4
    kr = [["A", 19],
          ["B", 1],
          ["C", 15],
          ["D", 7],
          ["E", 21],
          ["F", 13],
          ["G",8]]
    s1 = []
    s2 = []
    for i in kr:
        metki, koord = i[0], i[1]
        s1.append(metki)
        s2.append(koord)
    return sort(s1, s2, k)
        

main()
