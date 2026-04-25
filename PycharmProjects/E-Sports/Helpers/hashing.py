import hashlib
import os


class MySecurityVault:
    @staticmethod
    def get_random_bytes() -> bytes:
        return os.urandom(16)

    @staticmethod
    def create_hash(password: str, salt: bytes) -> str:
        return hashlib.sha256(password.encode() + salt).hexdigest()

    @staticmethod
    def verify_data(input_password: str, stored_hash: str, salt: bytes) -> bool:
        new_hash = hashlib.sha256(input_password.encode() + salt).hexdigest()
        return new_hash == stored_hash