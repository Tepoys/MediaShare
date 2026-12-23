from pydantic import SecretBytes, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )

    # --- Database
    DATABASE_URL: str

    # --- Password
    PEPPER: SecretBytes

    @field_validator("PEPPER")
    @classmethod
    def decode_pepper(cls, value: str) -> bytes:
        pepper = bytes.fromhex(value)

        if len(pepper) != 32:
            raise ValueError("PEPPER must be 32 bytes")

        return pepper


def get_settings() -> Settings:
    return Settings()


settings = get_settings()
