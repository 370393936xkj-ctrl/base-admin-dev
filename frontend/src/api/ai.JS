import request from "../utils/request";

export function sendAiQuery(data) {
  return request({
    url: "/ai/query",
    method: "post",
    data: data, // 发送 JSON Body: { question: "...", db_source: "mysql" }
  });
}
