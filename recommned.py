
# l1
# watched = {     # create raletive user
#     "A" : {1 ,2 }  , 
#     "B" : { 2 ,3 } , 
#     "C" : { 3 ,4 }  , 
#     "D"  : { 4 , 5}
# }


# def recommend(users ,watched ) :   
#     recommendation = set()   # create box  

#     for other in watched : 
#         if other == users :   #DON'T COUNT USER IN PARAMETERS
#             continue 


#         common = watched[other] & watched[users]   # FIND INTERSEC OF USERS

#         if len(common)  > 0   :   # FIND SAMILARITY
#             recommendation |= (watched[other] - watched[users])  # UNION AND DIFFERENT LOGIC


    
#     return recommendation


# print(recommend("A" , watched))







# level up   adding score ranking for recommend user that never watched
watched = {     # create raletive user
    "A" : {1 ,2 }  , 
    "B" : { 2 ,3 } , 
    "C" : { 3 ,4 }  , 
    "D"  : { 4 , 5}
}

from collections import defaultdict 

def recommend_ranked(user, watched) : 
    score  = defaultdict(int) 

    for other in watched  : 
        if other == user : 
            continue 


        common = watched[user] & watched[other] 


        if len(common) > 0 : 
            for item in watched[other] : 
                if item not in watched[user] : 
                    score[item] += len(common)

    return sorted(score.items() , key= lambda x  : x[1] , reverse=True )


print(recommend_ranked("A" , watched))
print(recommend_ranked("B" , watched))

