from pydantic_settings import BaseSettings,SettingsConfigDict


_base_config=SettingsConfigDict(
    env_file="./.env",
    env_ignore_empty=True,
    extra="ignore",
)

class DatabaseSettings(BaseSettings):
    POSTGRES_SERVER:str
    POSTGRES_PORT:int
    POSTGRES_USER:str
    POSTGRES_PASSWORD:str
    POSTGRES_DB:str
    POSTGRES_URL: str
    model_config =_base_config



class SecuritySettings(BaseSettings):
    JWT_SECRET:str
    JWT_ALGORITHM:str
    model_config = _base_config

settings = DatabaseSettings()#db_settings olmalidi burda amma diger fayllarda da ad deyismeliyem deye deyismirem
security_settings = SecuritySettings()

print(settings.POSTGRES_SERVER)