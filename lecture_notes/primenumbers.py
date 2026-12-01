# create a function to determine if a positive integer is a prime number

def isprime(num):
    if num <= 0 or type(num) != int:
        return "try again. choose a new number"
    else:
        if num == 1: 
            return "neither"
        elif num == 2:
            return "is a prime number"
        else:
            if num % 2 == 0:
                return "composite number"
            else:
                for i in range(2, num):
                    if num % i == 0:
                        return "composite number"
                    else:
                        return "prime number"

print(isprime(34))
print(isprime(13))