fruits=["mango","apple","banana","orange","pineapple","watermelon","guava","kiwi"]
"""for fruit in fruits:
    print(fruit)
     """ # here we can see that in output all the fruits are show .so ,solving these problem we can use iterators
basket = iter(fruits)
print(basket)
print(next(basket))
print(next(basket))
print(next(basket))
print(next(basket)) # here we can see that as our wish we can print one by one fruit by the using of iterator.

#genrator
def square(limit):
    x = 0
    while x < limit:
        yield x * x
        yield x * x * x
        x += 1
a = square(4)
print(next(a),next(a))
print(next(a),next(a))
print(next(a),next(a))
print(next(a),next(a))
# Here we are using both iterators and genrators both simultaneously.