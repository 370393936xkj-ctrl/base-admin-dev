import request from "../../utils/request";
// 1. 获取某一组配置 (如 'llm_setting' 或 'his_db')
export function getConfigList(group) {
  return request({
    url: `/api/config/list/${group}`,
    method: "get",
  });
}

// 2. 保存配置 (批量)
// data 结构: { group: "his_db", items: [{key: "db_host", value: "..."}] }
export function saveConfig(data) {
  return request({
    url: "/api/config/save",
    method: "post",
    data,
  });
}

// 3. 测试数据库连接
// data 结构对应后端的 TestDBReq Schema
export function testDbConnection(data) {
  return request({
    url: "/api/config/test-db",
    method: "post",
    data,
  });
}
