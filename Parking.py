minutes_free=15
hour_first=20_000
hour_next=15_000
cap_dayli=150_000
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
                if minutes <= minutes_free:
                    fee=0
                    print("Data Park=" + plate, "And", Text)
                    print("Price=", fee)
                    break
                else :
                    hours=(minutes+59)//60
                    fee=hour_first+(hours-1)*hour_next
                    if(fee > cap_dayli):
                        fee = cap_dayli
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