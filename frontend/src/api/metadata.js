import request from "../utils/request";

export const metadataApi = {
  // 获取整个数据源结构 (包含表和字段)
  getDataSource(sourceId) {
    return request({
      url: `/api/db-scan/metadata/${sourceId}`,
      method: "get",
    });
  },

  // 更新单个字段的注释或采样数据
  updateColumn(columnId, data) {
    return request({
      url: `/api/db-scan/column/${columnId}`,
      method: "patch",
      data,
    });
  },

  // (预留) 触发同步/重新扫描
  syncDataSource(data) {
    return request({
      url: "/api/db-scan/sync-metadata",
      method: "post",
      data,
    });
  },

  updateTable(tableId, data) {
    return request({
      url: `/api/db-scan/table/${tableId}`, // 记得带 /api 前缀
      method: "patch",
      data,
    });
  },

  // 新增：获取列表
  getDataSources() {
    return request({
      url: "/api/db-scan/list",
      method: "get",
    });
  },
};
