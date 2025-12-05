from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        CREATE TABLE IF NOT EXISTS `aerich` (
    `id` INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
    `version` VARCHAR(255) NOT NULL,
    `app` VARCHAR(100) NOT NULL,
    `content` JSON NOT NULL
) CHARACTER SET utf8mb4;
CREATE TABLE IF NOT EXISTS `users` (
    `id` INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
    `username` VARCHAR(50) NOT NULL UNIQUE,
    `password_hash` VARCHAR(128) NOT NULL,
    `created_at` DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6)
) CHARACTER SET utf8mb4;"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        """


MODELS_STATE = (
    "eJztlW1v2jAQx78KyismdVWbQYv2LqVMZRowtek2taoik5jEwrHT2BlFFd99PichT4BA6r"
    "Qi7Z3zvzv77hf77tUIuYepOLVwTNzA+Nx6NRgKsVrULCctA0VRoYMg0ZRqV1T4TIWMkSuV"
    "OkNUYCV5WLgxiSThTKksoRRE7ipHwvxCShh5TrAjuY9lgGNleHxSMmEefsEi/4zmzoxg6l"
    "VSJR6crXVHLiOtDZn8oh3htKnjcpqErHCOljLgbO1NmATVxwzHSGLYXsYJpA/ZZXXmFaWZ"
    "Fi5piqUYD89QQmWp3D0ZuJwBP5WN0AX6cMpH87xz2el9uuj0lIvOZK1crtLyitrTQE1gbB"
    "srbUcSpR4aY8HtN44FpNSA1w9QvJleKaSGUCVeR5gD28UwFwqIxcV5I4ohenEoZr6EC252"
    "uzuY/bBu+zfWbVt5fYBquLrM6R0fZyYztQHYAiQ8jQMgZu7HCfD87GwPgMprK0BtqwJUJ0"
    "qcvsEqxK93k/FmiKWQGsh7pgp89IgrT1qUCPn0PrHuoAhVQ9KhEM+0DK89sn7Vufa/Ta40"
    "BS6kH+td9AZXijG0zNm89PhBmCJ3vkCx5zQs3OTbfJum0AzrCmLI16ygYqgvGyL3Qjf0xn"
    "DR+s7RkigP8X+yHNtkgd+m1wd0xXLM27TGv06x0hi7+/TF7va22G10xQgJseDq8QVIBIeg"
    "bAQe6agxe/uMGrO3fdSArTZqYgwlO2jDtLlWFklCvGXiVCJrSL0s9DRfvFPAqgZvwugyew"
    "07+NrD0eDOtkbfK5Po2rIHYDG1uqyp7Yvar1hv0vo5tG9a8Nl6mIwH9YG19rMfDMgJJZI7"
    "jC8c5JUebq7mYP7tfFv9AUPyOeU="
)
