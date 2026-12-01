#intilize dictionary
test_dict={'divisha':2,'is':2,'best':2,'in':2,'kindness':1}

#printing orignal dictionry
print("The origanal dictionary:" + str(test_dict))

#intlize value
k = 2

#using loop
#selective key values in dictionary 
res = 0
for key in test_dict:
    if test_dict[key] == k:
        res = res + 1

#printing results 
print("frequency of k is:" + str(res))
