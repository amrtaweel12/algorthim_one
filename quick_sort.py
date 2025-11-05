import random
def quick_sort(array, p, r): # p stand for first index in array while r stand for last
    
    if(r > p):
        random_index = random.randint(p, r)
        temp = array[r]
        array[r] = array[random_index]
        array[random_index] = temp
        store_index = p
        i = p
        while i < r:
            if(array[i] < array[r]):
                temp = array[store_index]
                array[store_index] = array[i]
                array[i] = temp
                store_index += 1
            i += 1
        temp = array[r]
        array[r] = array[store_index]
        array[store_index] = temp
        quick_sort(array ,p, store_index - 1)
        quick_sort(array, store_index + 1, r)
a = [50, 60, 10, 80]
quick_sort(a,0, 3)
print(a)