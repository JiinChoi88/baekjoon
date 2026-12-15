n = int(input())
box = list(set(input() for _ in range(n)))

#[h, hi, run, hello, rerun, running]
count = 0
for a in box:
    is_prefix = False
    for b in box:
        if a != b and b.startswith(a):
            is_prefix = True
            break
    if not is_prefix:
        count += 1

print(count)