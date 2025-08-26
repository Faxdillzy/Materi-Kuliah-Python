# program untuk mencetak bilangan prima dari 1 hingga 20
for num in range(2, 21):
    is_prime = True
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        print(f"{num} adalah bilangan prima")