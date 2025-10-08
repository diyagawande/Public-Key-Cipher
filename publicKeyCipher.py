# Diya Gawande
# 4/21/25

import sys, math

SYMBOLS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz1234567890 !?."

def readKeyFile(filename):
    with open(filename) as f:
        keySize, n, key = f.read().split(',')
        return int(keySize), int(n), int(key)

def getBlocksFromText(message, blockSize):
    blockInts = []
    for blockStart in range(0, len(message), blockSize):
        blockInt = 0
        for i in range(blockStart, min(blockStart + blockSize, len(message))):
            blockInt += SYMBOLS.index(message[i]) * (len(SYMBOLS) ** (i % blockSize))
        blockInts.append(blockInt)
    return blockInts

def getTextFromBlocks(blockInts, messageLength, blockSize):
    message = []
    for blockInt in blockInts:
        blockMessage = []
        for i in range(blockSize - 1, -1, -1):
            if len(message) + i < messageLength:
                charIndex = blockInt // (len(SYMBOLS) ** i)
                blockInt %= len(SYMBOLS) ** i
                blockMessage.insert(0, SYMBOLS[charIndex])
        message.extend(blockMessage)
    return ''.join(message)

def encryptMessage(message, keyFile, blockSize=None):
    keySize, n, e = readKeyFile(keyFile)
    if blockSize is None:
        blockSize = int(math.log(2 ** keySize, len(SYMBOLS)))
    blocks = getBlocksFromText(message, blockSize)
    encryptedBlocks = [str(pow(block, e, n)) for block in blocks]
    return ','.join(encryptedBlocks), blockSize

def decryptMessage(message, messageLength, keyFile, blockSize):
    keySize, n, d = readKeyFile(keyFile)
    encryptedBlocks = [int(block) for block in message.split(',')]
    decryptedBlocks = [pow(block, d, n) for block in encryptedBlocks]
    return getTextFromBlocks(decryptedBlocks, int(messageLength), blockSize)

def main():
    pubKey = input("Enter public key filename: ")
    privKey = input("Enter private key filename: ")
    mode = input("Encrypt (E) or Decrypt (D): ").upper()

    if mode == 'E':
        message = input("Enter message to encrypt: ")
        encrypted, blockSize = encryptMessage(message, pubKey)
        print("Encrypted message:\n", encrypted)
        print("Block size:", blockSize)
        print("Message length:", len(message))

    elif mode == 'D':
        message = input("Enter message to decrypt: ")
        msgLen = input("Enter original message length: ")
        blockSize = int(input("Enter block size: "))
        decrypted = decryptMessage(message, msgLen, privKey, blockSize)
        print("Decrypted message:\n", decrypted)
    else:
        print("Invalid option. Please choose 'E' or 'D'.")

if __name__ == '__main__':
    main()
