#Xavier Cunningham 
#zvnz0038@leeds.ac.uk
#202028992

from Cryptodome.Random import get_random_bytes

class ARC4:
    """
    Attributes:
        S (list): The internal state of the ARC4 cipher. It is an array of 256 8-bit unsigned integers.
    """
    def __init__(self, key: bytes) -> None:
        """
        TODO: The constructor should implement the ARC4 key scheduling algorithm (KSA) as specified on the worksheet

        Parameters:
            key (bytes): The key should be 5 to 256 bytes long
        """
        if (5 <= len(key) <= 256) == False:
            raise ValueError("The key must be 5 to 256 bytes long")

        self.S = [i for i in range(256)]
        j = 0

        for i in range(256): 
            j = ( j + self.S[i] + key[i % len(key)] ) % 256
            temp = self.S[i]
            self.S[i] = self.S[j]
            self.S[j] = temp
        
    def prga(self, keystream_length:int) -> bytes:
        """gi
        TODO: This function should implement the ARC4 pseudorandom generation algorithm (PRGA) as specified on the worksheet

        Parameters:
            keystream_length (int): The plaintext length

        Returns:
            bytes: The keystream
        """
        # TODO: REPLACE WITH YOUR IMPLEMENTATION


        keystream = b""
        j = 0
        i = 0

        for null in range(keystream_length):
            i = (i + 1) % 256
            j = (j + self.S[i]) % 256

            temp = self.S[i]
            self.S[i] = self.S[j]
            self.S[j] = temp

            t = (self.S[i] + self.S[j]) % 256 
            keystream += bytes([self.S[t]])
            

        return keystream
 
    def encrypt(self, plaintext:bytes) -> bytes:
        """
        Encrypts the plaintext using the ARC4 cipher.

        TODO: Your implementation should:
            1. Generate a keystream as long as the plaintext
            2. XOR the keystream with the plaintext

        Parameters:
            plaintext (bytes): The plaintext to be encrypted
        Returns:
            bytes: The ciphertext
        """
        # TODO: REPLACE WITH YOUR IMPLEMENTATION

        ciphertext = b""
        keystream = self.prga(len(plaintext))
        for i in range(len(plaintext)):
            convertedbyte = plaintext[i] ^ keystream[i]
            ciphertext += bytes([convertedbyte])
        
        return ciphertext

    def decrypt(self, ciphertext:bytes) -> bytes:
        """
        Decrypts the ciphertext using the ARC4 cipher.

        TODO: Your implementation should:
            1. Generate a keystream as long as the ciphertext
            2. XOR the keystream with the ciphertext

        Parameters:
            ciphertext (bytes): The ciphertext to be decrypted
        Returns:
            bytes: The plaintext
        """
        
        plaintext = b""

        keystream = self.prga(len(ciphertext))
        for i in range(len(ciphertext)):
            convertedbyte = ciphertext[i] ^ keystream[i]
            plaintext += bytes([convertedbyte])

        return plaintext

def main():
    key = get_random_bytes(32)
    alice_cipher = ARC4(key)
    message = b"Hello World!"
    ciphertext = alice_cipher.encrypt(message)
    print(ciphertext)
    bob_cipher = ARC4(key)
    plaintext = bob_cipher.decrypt(ciphertext)
    print(plaintext)
    assert plaintext == message

if __name__ == "__main__":
    main()
