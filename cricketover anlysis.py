def analyse(balls):
    total,count,boundaries,faced=0,0,0,0
     
    for i in balls:
        faced+=1
        if i==4 or i==6:
            boundaries+=1
        if i=='W':
            count+=1
            break
        else:
            total=total+i
    SR=round(total/faced*100,2)
    print("Total Score=",total)
    print("Number of wickets in this over=",count)
    print("Strike rate=",SR)
    print("Number of boundaries=",boundaries)
balls = [1, 4, 6, 0, 6, 2]
analyse(balls)
