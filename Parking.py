MINUTES_FREE=15
HOUR_FIRST=20_000
HOUR_NEXT=15_000
CAP_DAYLI=150_000
car_count=0
total_income=0
free_count=0
fee_max=-1
plate=""
plate_max=""
cars=[]
while True :
    plate = input ("youre Plate=")
    if plate == "end" :
        break
    elif plate == "End":
        break
    elif plate =="":
        print("Plate is empty")
    else:
        while True:

            Text = input ("Minutesparked=")
            if  Text.isdecimal() and int (Text) >0:
                minutes = int (Text)
                if minutes <= MINUTES_FREE:
                    fee=0
                    print("Data Park=" + plate, "And", Text)
                    print("Price=", fee)
                    break
                else :
                    hours=(minutes+59)//60
                    fee=HOUR_FIRST+(hours-1)*HOUR_NEXT
                    if(fee > CAP_DAYLI):
                        fee = CAP_DAYLI
                    print ("Data Park="+plate,"And Time park",Text)
                    print ("Price=",fee)
                    break
            else:
                print ("Error")
        car_count+=1
        total_income+=fee
        cars.append([plate,fee,minutes])

        if fee==0:
            free_count+=1
        if fee >fee_max:
            fee_max=fee
            plate_max=plate

if car_count == 0:
    print("No cars were recorded.")
else:
    print("car_count=", car_count, )
    print("total_income=", total_income, "free_count=", free_count, sep="|")
    print("plate_max=", plate_max, "fee_max=", fee_max,sep=" | ")
    print(f"average={total_income/car_count:.2f}")

    print("Table")
    print("Plate", "minutes","Price", sep="|")
    for plate, fee, minutes in cars :
        print(plate,minutes,fee,sep="|")
