from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        CREATE TABLE IF NOT EXISTS `base_data_sources` (
    `id` INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
    `name` VARCHAR(100) NOT NULL COMMENT '连接名称，如：市一医院HIS',
    `db_type` VARCHAR(20) NOT NULL COMMENT 'mysql/postgresql',
    `config` JSON NOT NULL COMMENT '数据库连接配置',
    `created_at` DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    `updated_at` DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6)
) CHARACTER SET utf8mb4 COMMENT='用户配置的数据库连接源';
        CREATE TABLE IF NOT EXISTS `base_meta_tables` (
    `id` INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
    `name` VARCHAR(100) NOT NULL COMMENT '物理表名，如 zy_br_info',
    `original_comment` VARCHAR(255) COMMENT '数据库原始注释',
    `business_name` VARCHAR(100) COMMENT '业务名称，如：住院病人信息表',
    `description` LONGTEXT COMMENT 'AI生成的详细表用途描述',
    `is_active_for_ai` BOOL NOT NULL COMMENT '是否允许AI查询此表' DEFAULT 0,
    `updated_at` DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
    `data_source_id` INT NOT NULL,
    UNIQUE KEY `uid_base_meta_t_data_so_112550` (`data_source_id`, `name`),
    CONSTRAINT `fk_base_met_base_dat_1a87e757` FOREIGN KEY (`data_source_id`) REFERENCES `base_data_sources` (`id`) ON DELETE CASCADE
) CHARACTER SET utf8mb4 COMMENT='表元数据：存放扫描到的表，以及人为/AI 补充的业务含义';
        CREATE TABLE IF NOT EXISTS `base_meta_columns` (
    `id` INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
    `name` VARCHAR(100) NOT NULL COMMENT '物理字段名，如 zyh',
    `field_type` VARCHAR(50) NOT NULL COMMENT '字段类型，如 VARCHAR(20)',
    `is_pk` BOOL NOT NULL COMMENT '是否主键' DEFAULT 0,
    `is_nullable` BOOL NOT NULL COMMENT '是否可空' DEFAULT 1,
    `comment` VARCHAR(255) COMMENT '字段业务含义(最终喂给AI的内容)',
    `sample_values` VARCHAR(500) COMMENT '前几行采样数据',
    `table_id` INT NOT NULL,
    UNIQUE KEY `uid_base_meta_c_table_i_f44356` (`table_id`, `name`),
    CONSTRAINT `fk_base_met_base_met_def84e0f` FOREIGN KEY (`table_id`) REFERENCES `base_meta_tables` (`id`) ON DELETE CASCADE
) CHARACTER SET utf8mb4 COMMENT='字段元数据：存放扫描到的字段，以及最关键的‘字段含义’';"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        DROP TABLE IF EXISTS `base_meta_tables`;
        DROP TABLE IF EXISTS `base_meta_columns`;
        DROP TABLE IF EXISTS `base_data_sources`;"""


MODELS_STATE = (
    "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"
    "zybun/KJn9eoA9QP7/6f/N1mSw"
)
