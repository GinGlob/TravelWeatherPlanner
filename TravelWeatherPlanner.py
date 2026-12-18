distance_mi = 1
is_raining = False
has_bike = True
has_car = True
has_ride_share_app = True


if not distance_mi:
    print('False')
elif distance_mi <= 1:
    if is_raining is False:
        print('True')
    elif is_raining:
        print('False')  
elif distance_mi > 1 and distance_mi <= 6: 
    if has_bike is False and is_raining:
        print('False')
    elif has_bike is False and is_raining is False:
        print('False')
    elif has_bike and is_raining is False:
        print('True')
    elif has_bike and is_raining:
        print('False')
elif distance_mi > 6:
    if has_car or has_ride_share_app:
        print('True')
    elif has_car is False and has_ride_share_app is False:
        print('False')
else:
    print('True')

