from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE `users` ADD `is_active` BOOL NOT NULL COMMENT '是否启用' DEFAULT 1;
        ALTER TABLE `users` ADD `is_deleted` BOOL NOT NULL COMMENT '是否逻辑删除' DEFAULT 0;
        ALTER TABLE `roles` ADD `is_deleted` BOOL NOT NULL COMMENT '是否逻辑删除' DEFAULT 0;"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE `roles` DROP COLUMN `is_deleted`;
        ALTER TABLE `users` DROP COLUMN `is_active`;
        ALTER TABLE `users` DROP COLUMN `is_deleted`;"""


MODELS_STATE = (
    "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"
    "2qb/Qt31SHY9ktX85+bDH+h7ZX0="
)
