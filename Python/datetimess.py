import datetime

user=input("Enter date :")
def proper_date(P):
    text=P
    for x in P:
        if "," in text:
            d=text.split(",")
        elif " " in text:
            d=text.split(" ")
        elif "/" in text:
            d=text.split("/")
    print (type(d))
    M=int(d[1])
    for y in d:
        int(y)
        if len(y)==4:
            Y=y
    if Y in d[0]:
        D=int(d[-1])
    else:
        D=int(d[0])
    Y=int(Y)
    t=datetime.datetime(Y,M,D)
    print(type(Y))
    print(type(M))
    print(type(D))
    print(t)

proper_date(user)
