from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        CREATE TABLE IF NOT EXISTS `roles` (
    `id` INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
    `name` VARCHAR(50) NOT NULL UNIQUE COMMENT '角色名称，如：管理员',
    `slug` VARCHAR(50) NOT NULL UNIQUE COMMENT '角色标识，如：admin',
    `description` VARCHAR(200) COMMENT '角色描述',
    `created_at` DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6)
) CHARACTER SET utf8mb4 COMMENT='角色表';
        CREATE TABLE `user_roles` (
    `role_id` INT NOT NULL REFERENCES `roles` (`id`) ON DELETE CASCADE,
    `users_id` INT NOT NULL REFERENCES `users` (`id`) ON DELETE CASCADE
) CHARACTER SET utf8mb4;"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        DROP TABLE IF EXISTS `user_roles`;
        DROP TABLE IF EXISTS `user_roles`;
        DROP TABLE IF EXISTS `roles`;"""


MODELS_STATE = (
    "eJztmFtv2jAUx78KylMndRWkXNK9pbRTmQZMLd2mXhSZxLmIxGaxsxZVfPfZTkyCAwxK14"
    "HES2TOOY7P+WH7/JUXLcIODMmJCePA9rVPlRcNgQiygeI5rmhgPM7t3EDBMBShII8ZEhoD"
    "mzKrC0ICmcmBxI6DMQ0wYlaUhCE3YpsFBsjLTQkKfiXQotiD1Icxc9w/MnOAHPgMifw5Hl"
    "luAENnLtXA4WsLu0UnY2HrIPpZBPLVhpaNwyRCefB4Qn2MZtEBotzqQQRjQCF/PY0Tnj7P"
    "LqtTVpRmmoekKRbmONAFSUgL5a7JwMaI82PZEFGgx1f5qNfqrbpx2qwbLERkMrO0pml5ee"
    "3pREGgN9Cmwg8oSCMExpzbbxgTnlIJXtsH8WJ6hSkKQpa4ilACW8VQGnKI+cZ5I4oReLZC"
    "iDzKN7jeaKxg9t28bl+Z10cs6gOvBrPNnO7xXubSUx8Hm4PkR2MDiFn4fgKsVatrAGRRSw"
    "EK3zxAtiKF6Rmch/jlpt9bDLEwRQF5i1iB905g0+NKGBD6uJtYV1DkVfOkI0J+hUV4R13z"
    "p8q1/bV/LihgQr1YvEW84Jwx5lemOyocfm4YAnv0BGLHKnmwjpfFll2RHqkWgIAnWPGKeX"
    "1ZE7kl4kIvNRdhX9laEhZBDp1l3zoL/9vEeINbsTjnba7Gf05x7mJsrHMvNpZfi43SrTgG"
    "hDxhdvh8QPxNUJYm7mmr0Y11Wo1uLG813Ke0mhjyki2woNtcMA8NIrik48zNVJA62dQTOd"
    "hRwKwGp4/CSXYaVvAddLqXNwOz+22uE12Yg0vu0YV1oliPmspfMXtJ5UdncFXhPyt3/d6l"
    "2rBmcYM7jecEEoothJ8s4BQOrrRKMO/Y3/INFOMQkvLe6QI0GWD+FLunw7ADZC+6zbLmd8"
    "3es4u32lTue2nNlxCZW0oTl3XEMBTHo9gDUk44FohHcCL5WWmvnNHPXGJK5qN+jBPPl2Zr"
    "hp2RZOtCmt6B5k3bvBDbySqBnK4UJSLvBaJE1rNclMxS+aso0R4S48zR2VNv8afRNDTlT1"
    "gSchAt7y5aNhUsOyFWlO3TqFedh6R15lYfEtet2sxyZuh8XAPMPgQ19qxXmzyyUdqL/0fm"
    "kDDxNuEu43eJe9Ootth4aDfL3IETBWg3UBdr2IC4Mu1V4DOs22sdlfyp7bIxg/4axPpaXz"
    "P0FV8z9AVfMw4S8yAxt5GYuXTaTmLK7yv7LjFlHarEzKX4vMQs6khVYxbk53YSU+ztBQpz"
    "+ge3Mxvi"
)
