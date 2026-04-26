yyyy, mm, dd = list(map(int, input().split('-')))

dd += int(input())
mm_prime = (dd-1)//30
dd = (dd-1)%30+1

mm += mm_prime
yyyy_prime = (mm-1)//12
mm = (mm-1)%12+1

yyyy += yyyy_prime

print(f'{yyyy}-{str(mm).zfill(2)}-{str(dd).zfill(2)}')