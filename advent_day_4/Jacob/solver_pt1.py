# OK, there is some algorithm called the KMP prefix function that sounds
# like it will solve one problem (Finding the shortest repeating substring)
# I am wondering if (this is probably insane) if I can use this as the scoring
# function of a min-max algorithm to generate the shortest repeating substring
# in the cases with illegible codes.

dummy_input = "aaaabaaa" * 3


def kmp_prefix(input_string: str):
    length = len(input_string)
    output = [0] * length
    border_length = 0

    for ii in range(1, length):
        print(f"{ii} ; {border_length}")
        if border_length == 0 and input_string[ii] != input_string[border_length]:
            output[ii] = 0
            print("base_case")
            continue

        if border_length > 0 and input_string[ii] != input_string[border_length]:
            border_length = output[border_length - 1]
            print("fallback_case")
            continue

        if input_string[ii] == input_string[border_length]:
            border_length += 1
            output[ii] = border_length
            print("matching_case")
            continue

    print(output)
    prefix = length - output[length - 1]
    print(prefix)
    if length % prefix == 0:
        return input_string[0:prefix]
    return None


print(kmp_prefix(dummy_input))
