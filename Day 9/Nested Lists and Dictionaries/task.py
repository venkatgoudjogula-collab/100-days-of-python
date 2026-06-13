capitals={
    "France":"Paris",
    "Germany":"Berlin",
}
#nested lists in dictionary
# travel_log={
#     "France":["Paris","Lille","Dijon"],
#     "Germany":["Stuttgart","Berlin"],
# }
# print(travel_log["France"][1])

# nested_list=["A","B",["C","D"]]
# print(nested_list)
# print(nested_list[2][1])

travel_log={
    "France":{
        "Cities_visited":["Paris","Lille","Dijon"],
        "total_visited":12
    },
    "Germany":{
        "City_visited":["Berlin","Hamburg",
"Stuttgart"],
    "total_visited":5
    },
}

print(travel_log)
print(travel_log["France"]["Cities_visited"][1])
print(travel_log["Germany"]["total_visited"])