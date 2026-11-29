# CRC (Cyclic Redundancy Check)
def xor_division(data, generator):
    data = list(data)
    n = len(generator)
    for i in range(len(data) - n + 1):
        if data[i] == '1':
            for j in range(n):
                data[i + j] = str(int(data[i + j]) ^ int(generator[j]))
    return ''.join(data[-(n - 1):])

data = input("Enter data bits: ").strip()
generator = input("Enter generator bits: ").strip()
if (not data or not generator or any(bit not in '01' for bit in data + generator)
        or generator[0] != '1' or generator[-1] != '1' or len(generator) < 2):
    print("Invalid input. Enter binary data and a valid generator.")
else:
    appended_data = data + '0' * (len(generator) - 1)
    crc = xor_division(appended_data, generator)
    codeword = data + crc
    print("Original data:", data)
    print("CRC remainder:", crc)
    print("Transmitted codeword:", codeword)
    received = input("Enter received codeword: ").strip()
    if len(received) != len(codeword) or any(bit not in '01' for bit in received):
        print("Invalid received codeword.")
    else:
        remainder = xor_division(received, generator)
        print("Receiver remainder:", remainder)
        if '1' not in remainder:
            print("No error detected.")
        else:
            print("Error detected in received data.")
