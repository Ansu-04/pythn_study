import datetime
date=int(input("Enter Date :"))
month=int(input("Enter Month :"))
year=int(input("Enter Year :"))
def DATE(*D):
    for x in D:
        print(x)
    d=datetime.datetime(D[0],D[1],D[2])
    print(d)
DATE(year,month,date)
