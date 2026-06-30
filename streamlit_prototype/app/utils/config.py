from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # input-spaltennamen und keywords
    NAME_COL: str = "Vollständiger Name"
    PREFERRED_KEYWORDS: list[str] = [
        "wunsch",
        "präferenz",
        "prefer",
        "choice",
        "prio",
        "wahl",
        "option",
        "selection",
        "pick",
        "rank",
    ]
    EXCLUDED_KEYWORDS: list[str] = [
        "ausschluss",
        "ausschließen",
        "exclusion",
        "exclude",
        "avoid",
        "no-go",
        "ablehnung",
        "reject",
        "never",
        "block",
        "veto",
    ]
    # output-spaltennamen
    GROUP_COL: str = "zugeteilte Gruppe"
    SCORE_COL: str = "Score"
    # timer-settings
    USE_TIMER: bool = False
    TIMEOUT_MS: int = 3600000  # 1hr

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
