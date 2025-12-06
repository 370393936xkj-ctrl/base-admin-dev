from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        CREATE TABLE IF NOT EXISTS `sys_config` (
    `id` INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
    `group` VARCHAR(50) NOT NULL COMMENT '配置分组',
    `key` VARCHAR(100) NOT NULL UNIQUE COMMENT '配置键名',
    `value` LONGTEXT COMMENT '配置值',
    `description` VARCHAR(200) COMMENT '中文描述',
    `is_sensitive` BOOL NOT NULL COMMENT '是否敏感信息' DEFAULT 0,
    `is_active` BOOL NOT NULL COMMENT '是否启用' DEFAULT 1,
    `created_at` DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    `updated_at` DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
    KEY `idx_sys_config_group_1e5874` (`group`),
    KEY `idx_sys_config_key_996101` (`key`)
) CHARACTER SET utf8mb4 COMMENT='系统全局配置表';"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        DROP TABLE IF EXISTS `sys_config`;"""


MODELS_STATE = (
    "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"
    "=="
)
