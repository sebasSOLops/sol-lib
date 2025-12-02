# test "#x = a(b,c) = b(c) = c = 2" -> cannot assign to function call

# def b(n):return n**2
# def a(n,m): return n + m
# 
# x = a(b,c) = b(c) = c = 2
# 
# print(x)

# cannot assign to literal

# x = 1 = b = 2
# 
# print(x,b)


class x:
    def y():
        def z():
            a = 1
            b = 2 
            c = 3 

            n = m = j = k = 0