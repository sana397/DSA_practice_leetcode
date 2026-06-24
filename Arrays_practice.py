#Arrays dsa practice
# creating an array
def create_array(ele=None):
    return list(ele) if ele is not None else[]

# iterate through array
def iterate_array(arr):
    for ele in arr:
        print(ele,end="")
    print()

# get an element
def get_element(arr,index):
    if 0<= index <len(arr):
        return arr[index]
    return None

# search an element
def search_element(arr,target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

#insert element
def insert_element(arr,index,value):
    arr.insert(index,value)
    return arr

# delete element
def delete_element(arr,index):
    if 0<=index<len(arr):
        return arr.pop(index)
    return None

#filter array
def filter_array(arr,condition):
    return [x for x in arr if condition(x)]

#fetch sub-array
def fetch_sub_array(arr,start,end):
    return arr[start:end]

#merge arrays
def merge_array(arr1, arr2):
    return arr1 + arr2

#reverse array
def reverse_array(arr):
    arr.reverse()
    return arr

def rotate_array(arr, k):
    n = len(arr)
    if n == 0:
        return arr
    k = k%n
    arr[:] = arr[k:] + arr[:k]
    return arr

#test section
if __name__ == "__main__":
    test_arr = [10 , 20 , 30 , 40 , 50]
    print("original:",test_arr)
    iterate_array(test_arr)

    print("search 30:", search_element(test_arr , 30))
    print("after insert 99 at index 2:",insert_element(test_arr.copy(), 2, 99))
    print("after delete index 3:",delete_element(test_arr.copy(),3))
    print("filtered >25:",filter_array(test_arr,lambda x: x>25))
    print("subarray:",fetch_sub_array(test_arr,1,4))
    print("merged:",merge_array([1,2],[3,4]))
    print("reveresed:",reverse_array(test_arr.copy()))
    print("rotated by two:",rotate_array(test_arr.copy() , 2))



    
