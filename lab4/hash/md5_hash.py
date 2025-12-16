import struct

# Left rotate
def left_rotate(x, amount):
    x &= 0xFFFFFFFF
    return ((x << amount) | (x >> (32 - amount))) & 0xFFFFFFFF

# Main MD5 function
def md5(message):

    # --- Step 1: Initialize variables ---
    a0 = 0x67452301
    b0 = 0xEFCDAB89
    c0 = 0x98BADCFE
    d0 = 0x10325476

    # --- Step 2: Preprocessing ---
    original_len_bits = (8 * len(message)) & 0xffffffffffffffff
    message += b"\x80"

    while (len(message) % 64) != 56:
        message += b"\x00"

    message += struct.pack("<Q", original_len_bits)

    # --- Step 3: Constants for MD5 ---
    # s specifies the per-round shift amounts
    s = [
        7,12,17,22, 7,12,17,22, 7,12,17,22, 7,12,17,22,
        5,9,14,20, 5,9,14,20, 5,9,14,20, 5,9,14,20,
        4,11,16,23, 4,11,16,23, 4,11,16,23, 4,11,16,23,
        6,10,15,21, 6,10,15,21, 6,10,15,21, 6,10,15,21
    ]

    # T constants (sine function)
    K = []
    for i in range(64):
        K.append(int(abs(__import__("math").sin(i + 1)) * (2**32)) & 0xFFFFFFFF)

    # --- Step 4: Process each 512-bit chunk ---
    for chunk_offset in range(0, len(message), 64):
        chunk = message[chunk_offset:chunk_offset + 64]
        M = list(struct.unpack("<16I", chunk))

        A, B, C, D = a0, b0, c0, d0

        for i in range(64):

            if 0 <= i <= 15:
                F = (B & C) | (~B & D)
                g = i
            elif 16 <= i <= 31:
                F = (D & B) | (~D & C)
                g = (5*i + 1) % 16
            elif 32 <= i <= 47:
                F = B ^ C ^ D
                g = (3*i + 5) % 16
            else:
                F = C ^ (B | ~D)
                g = (7*i) % 16

            F = (F + A + K[i] + M[g]) & 0xFFFFFFFF
            A = D
            D = C
            C = B
            B = (B + left_rotate(F, s[i])) & 0xFFFFFFFF

        # Add this chunk's hash to result
        a0 = (a0 + A) & 0xFFFFFFFF
        b0 = (b0 + B) & 0xFFFFFFFF
        c0 = (c0 + C) & 0xFFFFFFFF
        d0 = (d0 + D) & 0xFFFFFFFF

    # Final MD5 digest
    return "{:08x}{:08x}{:08x}{:08x}".format(a0, b0, c0, d0)


# --- Run Program ---
input_string = input("Enter string to hash: ")
print("MD5 Hash:", md5(input_string.encode()))
