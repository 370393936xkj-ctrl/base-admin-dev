from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        CREATE TABLE IF NOT EXISTS `menus` (
    `id` INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
    `name` VARCHAR(50) NOT NULL COMMENT '名称',
    `code` VARCHAR(50) NOT NULL UNIQUE COMMENT '权限标识',
    `type` VARCHAR(10) NOT NULL COMMENT '类型: menu/button' DEFAULT 'menu',
    `path` VARCHAR(100) COMMENT '前端路由',
    `icon` VARCHAR(50) COMMENT '图标',
    `parent_id` INT NOT NULL COMMENT '父ID' DEFAULT 0,
    `created_at` DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6)
) CHARACTER SET utf8mb4 COMMENT='权限/菜单表';"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        DROP TABLE IF EXISTS `menus`;"""


MODELS_STATE = (
    "eJztmW1vm0gQx78K8qtUyrUY8+RIfeEmOdWnc3JK3PbUukJrWGwUWFxYmlqVv/vNLqzBYF"
    "Nju4mj8xuEZ2dh5ufdmT/wsxWEDvbj1z0cefa0dSH9bBEUYDgpjZxLLTSb5XZmoGjsc1eU"
    "+4xjGiGbgtVFfozB5ODYjrwZ9UICVpL4PjOGNjh6ZJKbEuJ9S7BFwwmmUxzBwJevYPaIg3"
    "/gWPycPViuh31nJVTPYffmdovOZ9zWJ/RP7sjuNrbs0E8CkjvP5nQakqW3RyizTjDBEaKY"
    "XZ5GCQufRZflKTJKI81d0hALcxzsosSnhXS3ZGCHhPGDaGKe4ITd5Q+lrRqq2dFVE1x4JE"
    "uLsUjTy3NPJ3ICN8PWgo8jilIPjjHn9h1HMQupAu9yiqL19ApTSggh8DJCAayOoTDkEPOF"
    "cyCKAfph+ZhMKFvgiqbVMPvYu7t837s7A69XLJsQFnO6xm+yISUdY2BzkGxrNICYub9MgG"
    "1Z3gIgeG0EyMdWAcIdKU734CrEv+5vb9ZDLEwpgfxAIMEvjmfTc8n3Yvr1OLHWUGRZs6CD"
    "OP7mF+GdDXr/lrle/n37jlMIYzqJ+FX4Bd4BY1Yy3YfC5meGMbIfHlHkWJWRUAk3+VaHAi"
    "UoWxBBE86KZczyy5rIh5gX9Epz4fba1pKAR3zqLC+ts7C/jZ83qIrFOYcpjb+d4kph1Lap"
    "i9rmsqhVquIMxfFjCJtviuJpE5SViS+01SjmNq1GMTe3GjZWajURZilbaE23uYIR6gV4Q8"
    "dZmVlC6mRTX4uTIwUMOTi3xJ9nu6GG77A/uL4f9gb/rHSiq97wmo0o3DovWc/00l+xvIj0"
    "qT98L7Gf0ufbm+tyw1r6DT+3WEwooaFFwkcLOYWNK6wCzBP2t3wBRaGP4+raGSAyH4bsyF"
    "dPH7AjYq+rZlnzu4PrHGNVW4h1L6z5LXjkVqmJizwi7PPtUewBKacw4ogf8Fzws9JeuaSf"
    "DfEp2RidRmEymQqztcQOJOG+mKY1sHd/2bviy8mqgFzUihIe9xpRIvLZLEqWofxSlLRGid"
    "l1FDgqBjuautkq/QkbXE6i5clFS1PBchRipbR8NFV2RonRdeVR4rqyDZauqbDzNgL7GLXh"
    "qMo689Qqa/F5ZE7sJ5Mm3IX/MXHXTdmA87GtV7kjJ/DIcaAu5tCAeGnaTuAzrPtrnTL5ju"
    "3COUDfBbGy1dsMpeZthrLmbcZJYp4k5j4SM5dO+0lM8X7lpUtMkUdZYuZSfFViFnVkWWMW"
    "5Od+EpOv7VqFOcAkWacwub1WYQbgsbXC1A21M0q6uia/gULYcVjz6WjaRrlZ6z8ibA1dSP"
    "DLUVVwxl2QEoZtjMHLMMfSGYvtbXHiuTROKA3JW1aM5S5cWkUYLq2rNmgR1dXsVydF+z9U"
    "tPt0+FzHHodwsmGPNiEp/J9bo+Z7vahRj4Mph9KAqfB/utXJ63BrHde8IF5IzOlNWgJ3Ad"
    "ve7ntazee06ntj2vB1Md39LfEhdb2mqGzXI8wUvcOOhtZp7wb1N3yl9Oxmj03C//m56i5O"
    "9/9x7PwZijChVqO2vjLn1939UCVAXrv7lY7ev9qS5UF6/Onh8vRweejv84v/AAmmFvY="
)
