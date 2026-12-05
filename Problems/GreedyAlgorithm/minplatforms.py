#Minium platform to accomodate all the trains here
arrival=[900,940,950,1100,1500,1800]
departure=[910,1200,1120,1130,1900,2000]
arrival.sort()
departure.sort()
count=0
ans=0
i=0
j=0
while i<len(arrival) and j<len(departure):
    if arrival[i]<=departure[j]:
            count+=1
            ans=max(count,ans)
            i+=1
    else:
        count-=1
        j+=1
    
print(ans)





        
