def lfsr(seed, taps, length):
    state = seed.copy()
    result = []

    for _ in range(length):
        result.append(state[-1])

        new_bit = 0
        for t in taps:
            new_bit ^= state[t]

        state = [new_bit] + state[:-1]

    return result


# INITIAL SETUP
seed = [1, 0, 1, 1]   
taps = [0, 2]        
length = 15           

output = lfsr(seed, taps, length)

print("LFSR Output:")
print(output)