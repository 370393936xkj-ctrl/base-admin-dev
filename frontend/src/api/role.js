import request from "../utils/request";

// 1. 获取角色列表
export function getRoleList() {
  return request({
    url: "/api/roles/",
    method: "get",
  });
}

// 2. 【新增】创建角色
export function createRole(data) {
  return request({
    url: "/api/roles/",
    method: "post",
    data,
  });
}

// 3. 【新增】更新角色
export function updateRole(id, data) {
  return request({
    url: `/api/roles/${id}`,
    method: "put",
    data,
  });
}

// 4. 【新增】删除角色
export function deleteRole(id) {
  return request({
    url: `/api/roles/${id}`,
    method: "delete",
  });
}

// 5. 【新增】获取指定角色的菜单ID列表 (用于权限树回显)
export function getRoleMenus(id) {
  return request({
    url: `/api/roles/${id}/menus`,
    method: "get",
  });
}
