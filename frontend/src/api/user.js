import request from "../utils/request";

// 获取所有用户列表
export function getUserList() {
  return request({
    url: "/api/users/", // 对应后端的 @router.get("/") prefix="/api/users"
    method: "get",
  });
}

// 【新增】获取当前用户的菜单和权限
export function getMyPermissions() {
  return request({
    url: "/api/users/me/permissions",
    method: "get",
  });
}

export function createUser(data) {
  return request({
    url: "/api/users/",
    method: "post",
    data,
  });
}

// 【新增】更新用户
export function updateUser(id, data) {
  return request({
    url: `/api/users/${id}`,
    method: "put",
    data,
  });
}

// 【新增】删除用户
export function deleteUser(id) {
  return request({
    url: `/api/users/${id}`,
    method: "delete",
  });
}
