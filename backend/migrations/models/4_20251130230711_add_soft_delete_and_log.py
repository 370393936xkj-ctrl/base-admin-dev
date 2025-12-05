from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        CREATE TABLE IF NOT EXISTS `operation_logs` (
    `id` INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
    `username` VARCHAR(50) COMMENT '操作人用户名',
    `user_id` INT COMMENT '操作人ID',
    `ip_address` VARCHAR(50) COMMENT 'IP地址',
    `method` VARCHAR(10) NOT NULL COMMENT '请求方法: GET/POST...',
    `path` VARCHAR(200) NOT NULL COMMENT '请求路径',
    `status_code` INT NOT NULL COMMENT '响应状态码',
    `process_time` DOUBLE COMMENT '处理耗时(ms)',
    `description` VARCHAR(255),
    `created_at` DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6)
) CHARACTER SET utf8mb4 COMMENT='操作日志表';
        ALTER TABLE `menus` ADD `is_deleted` BOOL NOT NULL COMMENT '是否逻辑删除' DEFAULT 0;
        ALTER TABLE `menus` ADD `is_active` BOOL NOT NULL COMMENT '是否启用' DEFAULT 1;"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE `menus` DROP COLUMN `is_deleted`;
        ALTER TABLE `menus` DROP COLUMN `is_active`;
        DROP TABLE IF EXISTS `operation_logs`;"""


MODELS_STATE = (
    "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"
)
