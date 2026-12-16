morning_group={101,102,103,106}
afternoon_group={103,104,105,106}

fun_union=morning_group.union(afternoon_group)
Symbol_union=morning_group|afternoon_group
print(fun_union)
print("The union is : ",fun_union==Symbol_union)


fun_intersection=morning_group.intersection(afternoon_group)
symbol_intersection=morning_group&afternoon_group
print(fun_intersection)
print("The Intersection is : ",fun_intersection==symbol_intersection)


fun_Morningonlydifference=morning_group.difference(afternoon_group)
symbol_Morningonlydifference=morning_group-afternoon_group
print(fun_Morningonlydifference)
print("The Morning difference is : ",fun_Morningonlydifference==symbol_Morningonlydifference)


fun_Afternoononlydifference=afternoon_group.difference(morning_group)
symbol_Afternoononlydifference=afternoon_group-morning_group
print(fun_Afternoononlydifference)
print("The Afternoon difference is : ",fun_Afternoononlydifference==symbol_Afternoononlydifference)


fun_symmetricdifference=afternoon_group.symmetric_difference(morning_group)
symbol_symmetricdifference=afternoon_group^morning_group
print(symbol_symmetricdifference)
print("The Symmetric difference is : ",fun_symmetricdifference==symbol_symmetricdifference)
