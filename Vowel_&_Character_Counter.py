while True:
    i = input ("Enter your text : ")
    r = i.lower()
    s = r.split()
    if r == "stop" or r== "exit":
        print("Analysis stopped")
        break
    vc = 0 
    ac = 0
    ec = 0
    ic = 0
    oc = 0
    uc = 0
    cc = 0
    dc = 0
    sc = 0
    scp= 0
    for ch in r:
     if ch in "aeiou":
        vc +=1
        if ch =="a":
            ac+=1
        if ch =="e":
            ec+=1
        if ch =="i":
            ic+=1
        if ch =="o":
            oc+=1 
        if ch =="u":
            uc+=1     
     if ch not in "aeiou" and ch.isalpha():
        cc+=1
     if ch.isdigit():
        dc+=1
     if ch.isspace():
        sc +=1
     if not ch.isdigit() and not ch.isalpha() and not ch.isspace():
        scp +=1
    wc= len(s)
    tc = len(r)
    print("*"*50,"Vowel & Character Count","*"*50)
    print("Total Characters :",tc)
    print("Total Words :",wc)
    print("Total Vowels :",vc)
    print("Consonant count :",cc)
    print("'A' Count :",ac)
    print("'E' Count :",ec)
    print("'I' Count :",ic)
    print("'O' Count :",oc)
    print("'U' Count :",uc)
    print("Total Digits :",dc)
    print("Space count :",sc)
    print("Total number of Special Characters :",scp)
    print("*"*123)




