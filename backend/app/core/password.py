import hmac

from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerificationError, VerifyMismatchError

from app.core.config import settings

pepper = settings.PEPPER.get_secret_value()


# apply pepper through hmac sha256
def apply_pepper(password: str, pepper: bytes):
    return hmac.digest(pepper, password.encode("utf-8"), "sha256")


ph = PasswordHasher()


# Parent function needs to beware of argon2.exceptions.HashingError
def login(db, user, password):
    hash = 0  # TODO db.get_password_by_user()
    try:
        ph.verify(hash=hash, password=apply_pepper(password, pepper))
    except VerifyMismatchError, VerificationError, InvalidHashError:
        return False

    if ph.check_needs_rehash(hash):
        newHash = ph.hash(apply_pepper(password, pepper))
        # db set password to newHash
    return True
