def square_root_bisection(num, tol=1e-7, max_num=100):
    if num < 0:
        raise ValueError("Square root of negative number is not defined in real numbers")

    if num == 0 or num == 1:
        print(f"The square root of {num} is {num}")
        return num

    low = 0
    high = max(num, 1)
    iterations = 0

    while high - low > tol and iterations < max_num:
        mid = (low + high) / 2

        if mid * mid > num:
            high = mid
        else:
            low = mid

        iterations += 1

    if high - low <= tol:
        root = (low + high) / 2
        print(f"The square root of {num} is approximately {root}")
        return root

    print(f"Failed to converge within {max_num} iterations")
    return None
