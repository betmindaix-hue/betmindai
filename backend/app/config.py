from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # =========================
    # APP
    # =========================
    APP_NAME: str = "BetMind AI API"
    APP_ENV: str = "development"
    DEBUG: bool = True

    # =========================
    # DATABASE
    # =========================
    DATABASE_URL: str = "sqlite:///./betmind.db"

    # =========================
    # SECURITY
    # =========================
    SECRET_KEY: str = "change-this-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 10080

    # =========================
    # PAYMENT
    # =========================
    STRIPE_SECRET_KEY: str = ""
    STRIPE_PUBLISHABLE_KEY: str = ""
    STRIPE_WEBHOOK_SECRET: str = ""

    # =========================
    # EXTERNAL API
    # =========================
    API_FOOTBALL_KEY: str = ""
    FIXTURES_URL: str = "https://v3.football.api-sports.io/fixtures"
    LIVE_FIXTURES_URL: str = "https://v3.football.api-sports.io/fixtures?live=all"

    # =========================
    # AI / DATA
    # =========================
    MODEL_PATH: str = "ai_models/saved_models/elite_model.pkl"
    DATA_PATH: str = "data_pipeline/output/top5_leagues_2023.csv"

    # =========================
    # DEFAULTS
    # =========================
    DEFAULT_TIMEZONE: str = "Europe/Istanbul"

    # =========================
    # REDIS
    # =========================
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 0
    REDIS_URL: str = "redis://localhost:6379/0"

    # =========================
    # WORKERS
    # =========================
    RUN_WORKERS: bool = True

    # =========================
    # PYDANTIC SETTINGS
    # =========================
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    # =========================
    # BACKWARD COMPATIBILITY
    # =========================
    @property
    def app_name(self) -> str:
        return self.APP_NAME

    @property
    def app_env(self) -> str:
        return self.APP_ENV

    @property
    def debug(self) -> bool:
        return self.DEBUG

    @property
    def database_url(self) -> str:
        return self.DATABASE_URL

    @property
    def secret_key(self) -> str:
        return self.SECRET_KEY

    @property
    def algorithm(self) -> str:
        return self.ALGORITHM

    @property
    def access_token_expire_minutes(self) -> int:
        return self.ACCESS_TOKEN_EXPIRE_MINUTES

    @property
    def stripe_secret_key(self) -> str:
        return self.STRIPE_SECRET_KEY

    @property
    def stripe_publishable_key(self) -> str:
        return self.STRIPE_PUBLISHABLE_KEY

    @property
    def stripe_webhook_secret(self) -> str:
        return self.STRIPE_WEBHOOK_SECRET

    @property
    def api_football_key(self) -> str:
        return self.API_FOOTBALL_KEY

    @property
    def fixtures_url(self) -> str:
        return self.FIXTURES_URL

    @property
    def live_fixtures_url(self) -> str:
        return self.LIVE_FIXTURES_URL

    @property
    def model_path(self) -> str:
        return self.MODEL_PATH

    @property
    def data_path(self) -> str:
        return self.DATA_PATH

    @property
    def default_timezone(self) -> str:
        return self.DEFAULT_TIMEZONE

    @property
    def run_workers(self) -> bool:
        return self.RUN_WORKERS

    @property
    def redis_url(self) -> str:
        return self.REDIS_URL


settings = Settings()