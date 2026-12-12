# def max_sum(arr,k):
#     window_sum=0
#     for i in range(k):
#         window_sum+=arr[i]
#     maximum=window_sum

#     for right in range(k,len(arr)):
#         window_sum += arr[right]
#         window_sum -= arr[right-k]
#         maximum = max(maximum,window_sum)
#     print(maximum)
#     return maximum
     

# arr=[1,2,3,4,5,6]
# k=3
# if max_sum(arr,k):
#     print("the values are ")
# else:
#     print("not found ")


# fixed window size :  when the probelm ask to calculate consecutive window size 

