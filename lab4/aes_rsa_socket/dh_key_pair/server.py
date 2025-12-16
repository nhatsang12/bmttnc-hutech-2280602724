from cryptography.hazmat.primitives.asymmetric import dh
from cryptography.hazmat.primitives import serialization


# Generate DH parameters
def generate_dh_parameters():
    parameters = dh.generate_parameters(generator=2, key_size=2048)
    return parameters


# Generate DH server key pair (private + public)
def generate_server_key_pair(parameters):
    private_key = parameters.generate_private_key()
    public_key = private_key.public_key()
    return private_key, public_key


def main():
    # Generate DH parameters
    parameters = generate_dh_parameters()

    # Generate server DH key pair
    private_key, public_key = generate_server_key_pair(parameters)

    # Save public key to file
    with open("server_public_key.pem", "wb") as f:
        f.write(
            public_key.public_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PublicFormat.SubjectPublicKeyInfo
            )
        )

    print("Server DH public key saved to server_public_key.pem")


if __name__ == "__main__":
    main()
