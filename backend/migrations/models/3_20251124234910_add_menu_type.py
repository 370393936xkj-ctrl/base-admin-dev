from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        CREATE TABLE `role_menus` (
    `roles_id` INT NOT NULL REFERENCES `roles` (`id`) ON DELETE CASCADE,
    `menu_id` INT NOT NULL REFERENCES `menus` (`id`) ON DELETE CASCADE
) CHARACTER SET utf8mb4;"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        DROP TABLE IF EXISTS `role_menus`;"""


MODELS_STATE = (
    "eJztmW1vm0gQgP+K5U+plGsx5sWO1A9uklN9OienxL1WrSu0hsVGgcWF5VKr8n+/2YU1mB"
    "cXbDdx7vwFwezssvMwOzO7/Gh7voXd8PUAB445b1+0frQJ8jDc5FrOW220WKRyJqBo6nJV"
    "lOpMQxogk4LURm6IQWTh0AycBXV8AlISuS4T+iYoOmSWiiLifIuwQf0ZpnMcQMOXryB2iI"
    "W/41A8Lh4M28GutTFVx2Lv5nKDLhdcNiT0d67I3jY1TN+NPJIqL5Z07pO1tkMok84wwQGi"
    "mA1Pg4hNn80usVNYFM80VYmnmOljYRtFLs2YW5OB6RPGD2YTcgNn7C2/yR1FV3pdTemBCp"
    "/JWqKvYvNS2+OOnMDNuL3i7YiiWINjTLn9g4OQTakA73KOgnJ6mS45hDDxPEIBbBtDIUgh"
    "po5zIIoe+m64mMwoc3BZVbcw+3twd/l+cHcGWq+YNT44c+zjN0mTHLcxsClItjQaQEzUXy"
    "bAjiTVAAhalQB52yZAeCPF8RrchPjH/e1NOcRMlxzIDwQM/GI5Jj1vuU5Ivx4n1i0UmdVs"
    "0l4YfnOz8M5Gg095rpd/3r7jFPyQzgI+Ch/gHTBmIdN+yCx+Jpgi8+ERBZZRaPFlv0q32O"
    "TJXl6CCJpxVsxiZl+SRD6EPKAXkguXb00tEWiEp8zy0jIL+2z8vkFUzPY5TGj85RQ3AqNa"
    "Jy6q1WFRLUTFBQrDRx8W3xyF8yYoCx1faKqRe3VSjdyrTjWsLZdqAsxMNlBJtrmCFup4uC"
    "LjbPTMIbWSrq/FzZECBhusW+Iuk9Wwhe94OLq+Hw9Gf21koqvB+Jq1yFy6zEnPtNynWA/S"
    "+jgcv2+xx9bn25vrfMJa640/t9mcUER9g/iPBrIyC1dIBZgnzG+pAwW+i8Oi74wQWY59du"
    "XeMwTsiJhl0SxJfncwzjFGtZXweyFNX8FnbuSSuLAjwC5fHtkcEHPyA474AS8FPyPOlWv6"
    "SRPvkrTReeBHs7kQG2vsQBLei2kcAwf3l4Mr7k5GAeRqa1HC511SlAh7qouS9VR+WpS0J1"
    "Gvb8lwlXV27Wm9du4jVKicipYnL1qaFixHUazk3EdVJGsS6X1bmkS2LZkg6fdkdt9BIJ+i"
    "DlwVSWOaasEXn6fMCd1o1oS70D8m7lpP0uF+ampF7sjyHHIcqLM2NCCe67YT+ATr/rVOnn"
    "zXtOEeoO+CWK51miFvOc2QS04zTiXmqcTcp8T0MIkOUWKOYJz/Qokp7MiXmGkpvlliMn4V"
    "JSbvUiwxeVG6xt6gxMyu+7Ti3e+ziWOxl/7ZhB11P1u2/C/7bgfZGfCQtHVjwL2tZGMgvL"
    "B6Y7B2oDobA01XupOor6nSG8hfXYvVDF1VrdwlbNWfEOZDFy14shQFlHEfKkDd1Kegpfem"
    "rTM2t7fZjuetaUSpT96yHCr1YWgFYRhaU0woIRVbNV+dNiL/w43IPoVZuv04jnrXhDXahK"
    "TQf+6tRbrWs1uL42DKoTRgKvSfzjt5HG6XcU0D4kWLKb2JQ+AuYDv1foNu+QtaPO6nDU/5"
    "6e6H+4fcjqmywlY9wmwjZrGrrnY7u0H9BT+XHbPZblfoPz9Xzcbx+j+Olb9AASbUaJTWN/"
    "r8PLsfKgRIpatf7mrDq5osD5LjT2cCpzOB02+nWi5yqN9O6dlJ8bdT1eYyc16w35lA1eZy"
    "9S+BfDqm"
)
